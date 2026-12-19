# Source archive manifest — HLA prototype v0.6.1

- Received filename: `arkhitektura-chelovecheskoy-zhizni-preview-v0.6.1(2).zip`
- SHA-256 of original received archive: `ae8e020ff814cbfd62f06d53ec4e97d86c0c28b140024d280a231eb13c8a7b9c`
- ZIP entries: 29 (including directory entries)
- Files in original archive: 20
- Uncompressed file bytes: 373,373
- ZIP integrity (`testzip`): passed
- Unsafe archive paths: none detected
- Symbolic-link entries: none detected
- JavaScript syntax checks: 9/9 passed with `node --check`
- Browser interaction audit: pending
- HTTP smoke test in the original audit runtime: not completed; local background server could not be reached
- Original ZIP in GitLab root: **Verified** — `arkhitektura-chelovecheskoy-zhizni-preview-v0.6.1.zip` on `main` (104,539 bytes; blob `132d74349f3b0d2e4fcbcf5cd1fcea9d3229a8fa`). The uploaded blob's SHA-256 has not been independently recalculated from GitLab content.

## Imported source tree — verified 2026-12-17

- The extracted prototype source tree is committed under `prototype/v0.6.1/` in GitLab branch `main`.
- User's local commit: `755612d` — `chore(hla): import prototype v0.6.1 source files`.
- Push result reported by Git: `540915d..755612d main -> main` (successful).
- GitLab Repository Tree was queried after the push; it returned the expected directory structure and 19 tracked file blobs under `prototype/v0.6.1/`, including the HTML entry point, CSS, Markdown content, application modules, UI modules and launch scripts.
- The two macOS `.DS_Store` files were excluded.
- The tree listing confirms the imported tracked files are present. A byte-for-byte comparison against all 20 files in the original ZIP has not been performed; do not claim archive-to-tree identity.
- Original ZIP remains separately stored at repository root.

## Version metadata note

The archive filename says `v0.6.1`; the README heading says “design prototype 0.5” and also describes updates to 0.6. This inconsistency is recorded without modifying source files.

## Audit status

The source import does not complete project stage 1. Interactive browser scenarios, accessibility/security checks, final audit and owner acceptance remain open.
