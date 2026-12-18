# Asset Pipeline Specification

**Version:** 1.0.0  
**Status:** Implementation specification  
**Scope:** HLA Author Visual Library 1.0

## 1. Pipeline stages

1. **Register** — source, creator, depicted person, licence evidence, and intended-use profile are recorded.
2. **Rights gate** — explicit rights decision permits acquisition and/or processing. Unknown means deny.
3. **Acquire** — retrieve the exact source object over HTTPS; record UTC timestamp, final URL, response MIME, byte length, and original filename.
4. **Integrity gate** — verify file signature, decodeability, source checksum where available, and local SHA-256.
5. **Preserve** — store original bytes unchanged in restricted, backed-up storage.
6. **Process** — create derivatives from a copy of the verified original; never overwrite the original.
7. **Validate** — verify derivative format, dimensions, aspect ratio, visual crop, metadata, and hashes.
8. **Publish readiness** — only assets with cleared rights, verified provenance, successful integrity checks, and editorial approval may be marked integration-ready.

## 2. Rights gate requirements

Acquisition and processing are distinct permissions. A licence may allow display but restrict modification, or allow a web display but not redistribution. The manifest must record separate decisions for:
- copying/acquisition;
- public display;
- technical derivatives;
- hosting/CDN delivery;
- commercial use;
- secure backup;
- territory and term.

The processing command must fail closed if the record does not explicitly allow derivatives. The publish gate must fail closed if public display or hosting is not explicitly allowed.

## 3. File handling

- Accept only raster image formats required by the selected source (JPEG, PNG, TIFF, WebP); SVG and executable/document formats are out of scope for this portrait pipeline.
- Detect format from file content, not filename extension alone.
- Enforce a configurable maximum input size and pixel count to limit decompression bombs.
- Preserve EXIF/IPTC/XMP metadata in the archival original. Derivatives should retain only relevant, verified rights/creator/credit metadata and remove sensitive device/location metadata.
- Do not upscale low-resolution sources for quality claims.
- Do not apply face restoration, generative fill, or identity-changing retouching to historical originals. AI reconstructions are created as a separate source asset, never by altering a historical portrait, and must be registered under `image_type: ai_reconstruction` with complete generation provenance and visible disclosure.
- Use only non-destructive crop instructions; preserve the full original.
- Store processing software version and profile ID in the derivative record.

## 4. Derivative profile

Initial profile (to be visually calibrated after originals are acquired):
- `primary.webp`: longest edge 1200 px, preserve aspect ratio, WebP quality 86, no upscaling.
- `thumbnail.webp`: longest edge 480 px, preserve aspect ratio, WebP quality 82, no upscaling.
- Optional `display.jpg`: longest edge 1600 px, JPEG quality 88, progressive, no upscaling.
- Do not hard-crop automatically. If a card crop is needed, record a human-reviewed focal/crop rectangle separately and generate it only after visual approval.

## 5. Storage and access

- `originals/` is immutable and access-restricted.
- `derivatives/` contains reproducible outputs and may be public only after release approval.
- `permissions/` contains correspondence and licence evidence; keep private/restricted and do not commit personal contact data or confidential commercial terms to a public repository.
- `metadata/` contains public-safe provenance fields and hashes. Do not expose private email threads or licence invoices.
- Maintain at least one independent backup of originals and rights evidence.
- Public repository commits are allowed only where the licence explicitly permits redistribution of the image file itself.

## 6. Determinism and auditability

Record tool versions, exact processing parameters, input SHA-256, output SHA-256, run timestamp, and operator. A rerun with the same original, toolchain, and profile should produce the same visual dimensions and profile metadata; if encoder byte output varies by version, the tool version must be part of the run identity.

## 7. Security

- HTTPS only by default; reject insecure redirects.
- Limit redirects and reject redirects to unexpected schemes.
- Enforce content-length and actual byte limits.
- Never execute downloaded content.
- Decode images in a constrained process where practical.
- Keep archive permissions and secrets out of the repository.
- Log failures without exposing credentials or private correspondence.


## 8. AI reconstruction registration and processing

AI-generated portraits do not use the historical `acquire` command and must not be assigned a fabricated `source_page_url`, photographer, archive, capture date, or licence. Register the generated original with `image_type: ai_reconstruction`, a null historical `original_file_url`, an explicit synthetic-content rights basis, `generation_metadata` (provider/model, UTC creation timestamp, operator, prompt/reference summary, disclosure label), and a local SHA-256. If third-party reference material is used, its rights gate remains mandatory. Derivatives may be created only from the registered generated original; record input/output hashes, toolchain and profile. Set the visible disclosure to `AI-реконструкция` in every interface context. Generated images remain pending editorial review until accepted.

## 9. Controlled acquisition command

The CLI supports `acquire` for approved originals. It requires:
- `rights_status=cleared`;
- `acquisition_status=approved_to_acquire`;
- `acquisition_allowed=true`;
- a rights evidence reference, source page, HTTPS original URL, licence and attribution;
- explicit operator confirmation via `--confirm-download`.

It rejects insecure redirects, non-image content types, files above the configured size limit, mismatched source dimensions, and mismatched source-provided checksums. It refuses to overwrite an existing original or receipt. It writes the untouched original and a JSON acquisition receipt containing the final URL, timestamp, MIME type, detected format, dimensions, byte length, SHA-256 and source checksum verification result.

Example (only after the individual asset has passed its rights and owner-approval gates):

```bash
python scripts/author_visual_library.py acquire \
  --manifest prototype/v0.6.1/content/authors/author-images.json \
  --asset-id HLA-AIMG-ELIAS-001 \
  --output-dir restricted/author-visual-library/originals \
  --confirm-download
```

The current research manifest intentionally has no acquisition approvals, so this command must fail closed for all current records.


## 10. Network-enabled operator runner

`scripts/run_author_visual_library_intake.sh` runs manifest validation, controlled acquisition and derivative generation for the four currently rights-cleared candidates with direct original-file URLs (Kant, Darwin, Scheler, Elias). It updates the manifest with local paths and SHA-256 values through the CLI. Geertz is intentionally excluded until the IAS binary endpoint is resolved. All generated records remain `processed_pending_visual_review`; human visual review is required before primary selection or integration readiness.


AI reconstruction is a separate generation path; it must never be processed as a historical archive acquisition. Its provenance is recorded in the manifest and the UI must disclose its synthetic nature.
