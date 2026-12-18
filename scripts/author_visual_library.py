#!/usr/bin/env python3
"""Fail-closed tooling for HLA Author Visual Library 1.0.

Commands:
  validate --manifest PATH
  acquire --manifest PATH --asset-id ID --output-dir DIR --confirm-download
  process --manifest PATH --asset-id ID --input PATH --output-dir DIR
  verify --manifest PATH --asset-id ID --input PATH

Successful acquire/process commands update the manifest atomically with local paths,
checksums and derivative records; visual approval remains a separate human gate.

Processing requires explicit manifest fields:
  rights_status == "cleared"
  acquisition_status == "acquired_verified"
  derivatives_allowed is True
  processing_allowed is True
  original_sha256 matches the input file

The current research manifest intentionally lacks these approvals, so processing
will stop until an individual asset has passed its gates.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import os
import shutil
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:  # validation reports a clear dependency error
    Draft202012Validator = None
    FormatChecker = None

try:
    from PIL import Image, ImageOps, UnidentifiedImageError
except ImportError:  # validate can still run without Pillow
    Image = None
    ImageOps = None
    UnidentifiedImageError = Exception

ALLOWED_FORMATS = {"JPEG", "PNG", "TIFF", "WEBP"}
MAX_INPUT_BYTES = 80 * 1024 * 1024
MAX_PIXELS = 80_000_000
PROFILES = {
    "primary": {"max_edge": 1200, "quality": 86},
    "thumbnail": {"max_edge": 480, "quality": 82},
}


def load_manifest(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("assets"), list):
        raise ValueError("Manifest must be an object containing an assets array.")
    return data


def save_manifest(path: Path, manifest: dict[str, Any]) -> None:
    """Atomically persist manifest state after successful acquisition/processing."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)


def find_asset(manifest: dict[str, Any], asset_id: str) -> dict[str, Any]:
    matches = [a for a in manifest["assets"] if a.get("asset_id") == asset_id]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one asset_id={asset_id!r}; found {len(matches)}.")
    return matches[0]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_manifest(manifest: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    schema_path = Path(__file__).resolve().parents[1] / "docs/content/author-visual-library/ASSET_MANIFEST.schema.json"
    if not schema_path.is_file():
        errors.append(f"JSON Schema not found: {schema_path}")
    else:
        if Draft202012Validator is None or FormatChecker is None:
            errors.append("jsonschema dependency missing; install scripts/requirements-author-visual-library.txt")
            return errors
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        for issue in sorted(validator.iter_errors(manifest), key=lambda e: list(e.absolute_path)):
            location = ".".join(str(part) for part in issue.absolute_path) or "$"
            errors.append(f"schema {location}: {issue.message}")
    seen_ids: set[str] = set()
    primary_by_author: dict[str, int] = {}
    for index, asset in enumerate(manifest["assets"]):
        prefix = f"assets[{index}]"
        required_fields = ("asset_id", "author_id", "depicted_person", "image_type")
        if asset.get("image_type") != "ai_reconstruction":
            required_fields += ("source_page_url",)
        for field in required_fields:
            if not asset.get(field):
                errors.append(f"{prefix}: missing required field {field}")
        if asset.get("image_type") == "ai_reconstruction":
            generation = asset.get("generation_metadata") or {}
            for field in ("provider_model", "generated_at", "operator", "prompt_summary"):
                if not generation.get(field):
                    errors.append(f"{prefix}: AI reconstruction missing generation_metadata.{field}")
            if generation.get("disclosure") != "AI-реконструкция":
                errors.append(f"{prefix}: AI reconstruction must use disclosure='AI-реконструкция'")
            if asset.get("source_page_url") or asset.get("original_file_url"):
                errors.append(f"{prefix}: AI reconstruction must not claim a historical source URL")
            if asset.get("rights_status") != "not_applicable":
                errors.append(f"{prefix}: AI reconstruction rights_status must be not_applicable")
        asset_id = asset.get("asset_id")
        if asset_id:
            if asset_id in seen_ids:
                errors.append(f"{prefix}: duplicate asset_id {asset_id}")
            seen_ids.add(asset_id)
        if asset.get("is_primary") is True:
            author_id = asset.get("author_id", "<missing>")
            primary_by_author[author_id] = primary_by_author.get(author_id, 0) + 1
            if asset.get("asset_status") != "integration_ready":
                errors.append(f"{prefix}: primary asset must have asset_status=integration_ready")
        if asset.get("downloaded") is True:
            if not asset.get("original_sha256") and not asset.get("sha256"):
                errors.append(f"{prefix}: downloaded asset has no local SHA-256")
            if not asset.get("local_original_path"):
                errors.append(f"{prefix}: downloaded asset has no local_original_path")
    for author_id, count in primary_by_author.items():
        if count > 1:
            errors.append(f"author {author_id}: more than one primary asset")
    return errors


class HTTPSOnlyRedirectHandler(urllib.request.HTTPRedirectHandler):
    max_redirections = 5
    max_repeats = 5

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urllib.parse.urljoin(req.full_url, newurl)
        if urllib.parse.urlparse(target).scheme.lower() != "https":
            raise ValueError(f"Blocked non-HTTPS redirect: {target}")
        return super().redirect_request(req, fp, code, msg, headers, target)


def acquisition_gate(asset: dict[str, Any]) -> None:
    if asset.get("rights_status") != "cleared":
        raise PermissionError("Acquisition gate closed: rights_status must be 'cleared'.")
    if asset.get("acquisition_status") != "approved_to_acquire":
        raise PermissionError("Acquisition gate closed: acquisition_status must be 'approved_to_acquire'.")
    if asset.get("acquisition_allowed") is not True:
        raise PermissionError("Acquisition gate closed: acquisition_allowed must be true.")
    if not asset.get("rights_evidence_ref"):
        raise PermissionError("Acquisition gate closed: rights_evidence_ref is required.")
    if not asset.get("original_file_url") or not asset.get("source_page_url"):
        raise ValueError("Acquisition requires verified original_file_url and source_page_url.")
    parsed = urllib.parse.urlparse(str(asset["original_file_url"]))
    if parsed.scheme.lower() != "https" or not parsed.netloc:
        raise ValueError("Acquisition requires an HTTPS original_file_url.")
    if not asset.get("license") or not asset.get("attribution"):
        raise PermissionError("Acquisition gate closed: licence and attribution must be recorded.")


def verify_source_checksum(path: Path, source_metadata: dict[str, Any]) -> dict[str, Any] | None:
    checksum = source_metadata.get("checksum") or {}
    algorithm = checksum.get("algorithm")
    expected = checksum.get("value")
    if not algorithm or not expected:
        return None
    normalized = str(algorithm).lower().replace("-", "")
    try:
        digest = hashlib.new(normalized)
    except ValueError as exc:
        raise ValueError(f"Unsupported source checksum algorithm: {algorithm}") from exc
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    actual = digest.hexdigest()
    if actual.lower() != str(expected).lower():
        raise ValueError(f"Source checksum mismatch ({algorithm}): expected {expected}, actual {actual}")
    return {"algorithm": algorithm, "value": actual, "verified": True}


def acquire_asset(asset: dict[str, Any], output_dir: Path, confirm: bool, max_bytes: int = MAX_INPUT_BYTES) -> dict[str, Any]:
    acquisition_gate(asset)
    if not confirm:
        raise PermissionError("Acquisition requires explicit --confirm-download.")
    output_dir.mkdir(parents=True, exist_ok=True)
    asset_id = str(asset["asset_id"])
    receipt_path = output_dir / f"{asset_id}.acquisition.json"
    if receipt_path.exists():
        raise FileExistsError(f"Acquisition receipt already exists: {receipt_path}")
    request = urllib.request.Request(
        str(asset["original_file_url"]),
        headers={"User-Agent": "HLA-Author-Visual-Library/1.0 (provenance asset intake)"}
    )
    opener = urllib.request.build_opener(HTTPSOnlyRedirectHandler())
    temp_path: Path | None = None
    try:
        with opener.open(request, timeout=45) as response:
            final_url = response.geturl()
            if urllib.parse.urlparse(final_url).scheme.lower() != "https":
                raise ValueError(f"Blocked final non-HTTPS URL: {final_url}")
            content_type = response.headers.get_content_type()
            if content_type not in {"image/jpeg", "image/png", "image/tiff", "image/webp", "application/octet-stream"}:
                raise ValueError(f"Unexpected response content type: {content_type}")
            declared_length = response.headers.get("Content-Length")
            if declared_length and int(declared_length) > max_bytes:
                raise ValueError(f"Remote file exceeds size limit: {declared_length} bytes")
            with tempfile.NamedTemporaryFile(prefix=f"{asset_id}-", suffix=".intake", dir=output_dir, delete=False) as temp:
                temp_path = Path(temp.name)
                total = 0
                while True:
                    chunk = response.read(1024 * 1024)
                    if not chunk:
                        break
                    total += len(chunk)
                    if total > max_bytes:
                        raise ValueError(f"Downloaded file exceeds size limit: {max_bytes} bytes")
                    temp.write(chunk)
        fmt, width, height = inspect_image(temp_path)
        expected_meta = asset.get("source_file_metadata") or {}
        for key, actual in (("width", width), ("height", height)):
            expected = expected_meta.get(key)
            if expected is not None and int(expected) != actual:
                raise ValueError(f"Source metadata {key} mismatch: expected {expected}, downloaded {actual}")
        source_checksum = verify_source_checksum(temp_path, expected_meta)
        extension = {"JPEG": ".jpg", "PNG": ".png", "TIFF": ".tiff", "WEBP": ".webp"}[fmt]
        final_path = output_dir / f"{asset_id}{extension}"
        if final_path.exists():
            raise FileExistsError(f"Refusing to overwrite existing original: {final_path}")
        sha = sha256_file(temp_path)
        byte_length = temp_path.stat().st_size
        shutil.move(str(temp_path), final_path)
        temp_path = None
        receipt = {
            "asset_id": asset_id,
            "author_id": asset["author_id"],
            "source_page_url": asset["source_page_url"],
            "requested_file_url": asset["original_file_url"],
            "final_file_url": final_url,
            "acquired_at_utc": datetime.now(timezone.utc).isoformat(),
            "content_type": content_type,
            "detected_format": fmt,
            "width": width,
            "height": height,
            "bytes": byte_length,
            "sha256": sha,
            "source_checksum": source_checksum,
            "local_original_path": str(final_path),
            "acquisition_status": "acquired_verified"
        }
        receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return receipt
    finally:
        if temp_path is not None:
            try:
                temp_path.unlink(missing_ok=True)
            except OSError:
                pass


def rights_gate(asset: dict[str, Any]) -> None:
    required_true = ("derivatives_allowed", "processing_allowed")
    if asset.get("rights_status") != "cleared":
        raise PermissionError("Rights gate closed: rights_status must be 'cleared'.")
    if asset.get("acquisition_status") != "acquired_verified":
        raise PermissionError("Acquisition gate closed: acquisition_status must be 'acquired_verified'.")
    for field in required_true:
        if asset.get(field) is not True:
            raise PermissionError(f"Processing gate closed: {field} must be true.")
    if not asset.get("rights_evidence_ref"):
        raise PermissionError("Processing gate closed: rights_evidence_ref is required.")
    if not asset.get("attribution") or not asset.get("license") or not asset.get("source_page_url"):
        raise PermissionError("Processing gate closed: attribution, license and source_page_url are required.")


def inspect_image(path: Path) -> tuple[str, int, int]:
    if Image is None:
        raise RuntimeError("Pillow is required. Install scripts/requirements-author-visual-library.txt.")
    if not path.is_file():
        raise FileNotFoundError(path)
    size = path.stat().st_size
    if size <= 0 or size > MAX_INPUT_BYTES:
        raise ValueError(f"Input size {size} is invalid; allowed range is 1..{MAX_INPUT_BYTES} bytes.")
    with Image.open(path) as image:
        fmt = (image.format or "").upper()
        width, height = image.size
        if fmt not in ALLOWED_FORMATS:
            raise ValueError(f"Unsupported image format: {fmt}")
        if width <= 0 or height <= 0 or width * height > MAX_PIXELS:
            raise ValueError(f"Image dimensions/pixel count are invalid: {width}x{height}")
        image.verify()
    return fmt, width, height


def verify_asset(asset: dict[str, Any], input_path: Path) -> dict[str, Any]:
    fmt, width, height = inspect_image(input_path)
    digest = sha256_file(input_path)
    expected = asset.get("original_sha256") or asset.get("sha256")
    if not expected:
        raise ValueError("Manifest has no expected local SHA-256; record and review it before verification.")
    if digest.lower() != str(expected).lower():
        raise ValueError(f"SHA-256 mismatch: expected {expected}, actual {digest}")
    return {
        "asset_id": asset["asset_id"],
        "path": str(input_path),
        "format": fmt,
        "width": width,
        "height": height,
        "bytes": input_path.stat().st_size,
        "sha256": digest,
    }


def process_asset(asset: dict[str, Any], input_path: Path, output_dir: Path) -> list[dict[str, Any]]:
    rights_gate(asset)
    verified = verify_asset(asset, input_path)
    output_dir.mkdir(parents=True, exist_ok=True)
    outputs: list[dict[str, Any]] = []
    with Image.open(input_path) as original:
        image = ImageOps.exif_transpose(original).convert("RGB")
        for name, profile in PROFILES.items():
            derivative = image.copy()
            derivative.thumbnail((profile["max_edge"], profile["max_edge"]), Image.Resampling.LANCZOS)
            target = output_dir / f"{name}.webp"
            # Build a clean rights/provenance EXIF block; do not copy device/location metadata.
            exif = Image.Exif()
            exif[270] = str(asset["attribution"])       # ImageDescription / credit line
            if asset.get("creator"):
                exif[315] = str(asset["creator"])       # Artist
            exif[33432] = str(asset["license"])         # Copyright
            exif[37510] = ("ASCII\\x00\\x00\\x00" + str(asset["source_page_url"])).encode("utf-8")
            derivative.save(target, format="WEBP", quality=profile["quality"], method=6, exif=exif.tobytes())
            outputs.append({
                "profile": name,
                "path": str(target),
                "width": derivative.width,
                "height": derivative.height,
                "bytes": target.stat().st_size,
                "sha256": sha256_file(target),
                "input_sha256": verified["sha256"],
                "tool": "Pillow",
                "rights_metadata_embedded": True,
            })
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for command in ("validate", "acquire", "process", "verify"):
        p = sub.add_parser(command)
        p.add_argument("--manifest", required=True, type=Path)
        if command != "validate":
            p.add_argument("--asset-id", required=True)
        if command in ("process", "verify"):
            p.add_argument("--input", required=True, type=Path)
        if command in ("acquire", "process"):
            p.add_argument("--output-dir", required=True, type=Path)
        if command == "acquire":
            p.add_argument("--confirm-download", action="store_true", help="Confirm this rights-cleared acquisition.")
    args = parser.parse_args()

    try:
        manifest = load_manifest(args.manifest)
        if args.command == "validate":
            errors = validate_manifest(manifest)
            if errors:
                print("\n".join(f"ERROR: {e}" for e in errors), file=sys.stderr)
                return 1
            print(f"PASS: {len(manifest['assets'])} asset records structurally checked.")
            return 0

        asset = find_asset(manifest, args.asset_id)
        if args.command == "acquire":
            receipt = acquire_asset(asset, args.output_dir, args.confirm_download)
            asset["downloaded"] = True
            asset["sha256"] = receipt["sha256"]
            asset["original_sha256"] = receipt["sha256"]
            asset["local_original_path"] = receipt["local_original_path"]
            asset["acquisition_status"] = "acquired_verified"
            asset["asset_status"] = "acquired_verified"
            save_manifest(args.manifest, manifest)
            print(json.dumps(receipt, ensure_ascii=False, indent=2))
            return 0
        if args.command == "verify":
            print(json.dumps(verify_asset(asset, args.input), ensure_ascii=False, indent=2))
            return 0

        outputs = process_asset(asset, args.input, args.output_dir)
        asset["derivative_files"] = outputs
        asset["asset_status"] = "processed_pending_visual_review"
        save_manifest(args.manifest, manifest)
        print(json.dumps(outputs, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, PermissionError, RuntimeError, UnidentifiedImageError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
