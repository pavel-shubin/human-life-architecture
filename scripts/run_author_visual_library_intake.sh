#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

MANIFEST="prototype/v0.6.1/content/authors/author-images.json"
ORIGINALS="assets/author-visual-library/originals"
DERIVATIVES="assets/author-visual-library/derivatives"
CLI="scripts/author_visual_library.py"

# Only records with an explicitly cleared open licence and a verified original URL.
ASSET_IDS=(
  "HLA-AIMG-KANT-002"
  "HLA-AIMG-DARWIN-001"
  "HLA-AIMG-SCHELER-003"
  "HLA-AIMG-ELIAS-001"
)

python3 "$CLI" validate --manifest "$MANIFEST"

for ASSET_ID in "${ASSET_IDS[@]}"; do
  echo "== Acquiring $ASSET_ID =="
  python3 "$CLI" acquire \
    --manifest "$MANIFEST" \
    --asset-id "$ASSET_ID" \
    --output-dir "$ORIGINALS" \
    --confirm-download

  ORIGINAL_PATH="$(python3 - "$MANIFEST" "$ASSET_ID" <<'PY'
import json, sys
manifest_path, asset_id = sys.argv[1], sys.argv[2]
with open(manifest_path, encoding="utf-8") as stream:
    manifest = json.load(stream)
matches = [item for item in manifest["assets"] if item["asset_id"] == asset_id]
if len(matches) != 1 or not matches[0].get("local_original_path"):
    raise SystemExit(f"Missing acquired original path for {asset_id}")
print(matches[0]["local_original_path"])
PY
)"

  echo "== Processing $ASSET_ID =="
  python3 "$CLI" process \
    --manifest "$MANIFEST" \
    --asset-id "$ASSET_ID" \
    --input "$ORIGINAL_PATH" \
    --output-dir "$DERIVATIVES/$ASSET_ID"

  SITE_DERIVATIVES="prototype/v0.6.1/assets/author-visual-library/derivatives/$ASSET_ID"
  mkdir -p "$SITE_DERIVATIVES"
  cp "$DERIVATIVES/$ASSET_ID/primary.webp" "$SITE_DERIVATIVES/primary.webp"
  cp "$DERIVATIVES/$ASSET_ID/thumbnail.webp" "$SITE_DERIVATIVES/thumbnail.webp"
done

python3 "$CLI" validate --manifest "$MANIFEST"

echo
echo "Acquisition and derivative generation completed."
echo "All processed assets remain pending human visual review; do not mark primary or integration-ready yet."
