#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

MANIFEST="prototype/v0.6.1/content/authors/author-images.json"
ORIGINALS="assets/author-visual-library/originals"
DERIVATIVES="assets/author-visual-library/derivatives"
CLI="scripts/author_visual_library.py"
FAILED_ASSETS=()

# Only records with explicitly cleared open licences and verified source URLs.
ASSET_IDS=(
  "HLA-AIMG-KANT-002"
  "HLA-AIMG-DARWIN-001"
  "HLA-AIMG-SCHELER-003"
  "HLA-AIMG-ELIAS-001"
)

python3 "$CLI" validate --manifest "$MANIFEST"

for ASSET_ID in "${ASSET_IDS[@]}"; do
  echo "== Checking $ASSET_ID =="
  ORIGINAL_PATH="$(python3 - "$MANIFEST" "$ASSET_ID" <<'PY'
import json, pathlib, sys
manifest_path, asset_id = sys.argv[1], sys.argv[2]
manifest = json.loads(pathlib.Path(manifest_path).read_text(encoding="utf-8"))
matches = [item for item in manifest["assets"] if item["asset_id"] == asset_id]
if len(matches) != 1:
    raise SystemExit(f"Expected one manifest record for {asset_id}")
item = matches[0]
path = item.get("local_original_path")
if item.get("acquisition_status") == "acquired_verified" and path and pathlib.Path(path).is_file():
    print(path)
PY
)"

  if [[ -z "$ORIGINAL_PATH" ]]; then
    echo "== Acquiring $ASSET_ID =="
    if ! python3 "$CLI" acquire \
      --manifest "$MANIFEST" \
      --asset-id "$ASSET_ID" \
      --output-dir "$ORIGINALS" \
      --confirm-download; then
      echo "WARN: acquisition failed for $ASSET_ID; continuing with remaining candidates."
      FAILED_ASSETS+=("$ASSET_ID")
      sleep 12
      continue
    fi
    ORIGINAL_PATH="$(python3 - "$MANIFEST" "$ASSET_ID" <<'PY'
import json, sys
manifest_path, asset_id = sys.argv[1], sys.argv[2]
manifest = json.load(open(manifest_path, encoding="utf-8"))
matches = [item for item in manifest["assets"] if item["asset_id"] == asset_id]
if len(matches) != 1 or not matches[0].get("local_original_path"):
    raise SystemExit(f"Missing acquired original path for {asset_id}")
print(matches[0]["local_original_path"])
PY
)"
  fi

  echo "== Processing $ASSET_ID =="
  if [[ ! -f "$DERIVATIVES/$ASSET_ID/primary.webp" || ! -f "$DERIVATIVES/$ASSET_ID/thumbnail.webp" ]]; then
    if ! python3 "$CLI" process \
      --manifest "$MANIFEST" \
      --asset-id "$ASSET_ID" \
      --input "$ORIGINAL_PATH" \
      --output-dir "$DERIVATIVES/$ASSET_ID"; then
      echo "WARN: processing failed for $ASSET_ID; continuing with remaining candidates."
      FAILED_ASSETS+=("$ASSET_ID")
      sleep 12
      continue
    fi
  fi

  SITE_DERIVATIVES="prototype/v0.6.1/assets/author-visual-library/derivatives/$ASSET_ID"
  mkdir -p "$SITE_DERIVATIVES"
  cp "$DERIVATIVES/$ASSET_ID/primary.webp" "$SITE_DERIVATIVES/primary.webp"
  cp "$DERIVATIVES/$ASSET_ID/thumbnail.webp" "$SITE_DERIVATIVES/thumbnail.webp"
  sleep 12
done

python3 "$CLI" validate --manifest "$MANIFEST"

if (("${#FAILED_ASSETS[@]}" > 0)); then
  echo "WARN: some historical candidates remain pending: ${FAILED_ASSETS[*]}"
else
  echo "All four historical candidates acquired and processed."
fi
echo "Processed records remain pending human visual review; no primary/integration-ready status is assigned."
