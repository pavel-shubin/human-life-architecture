# HLA Author Visual Library 1.0 — Working Package

This directory contains the implementation plan and controls for acquiring, clearing, processing, validating, and preparing authentic author portraits.

## Documents

- [Acquisition Plan](ACQUISITION_PLAN.md)
- [Rights Clearance Plan](RIGHTS_CLEARANCE_PLAN.md)
- [Permission Request Templates](PERMISSION_REQUESTS.md)
- [Asset Pipeline Specification](ASSET_PIPELINE_SPEC.md)
- [Integration Contract](INTEGRATION_CONTRACT.md)
- [Acceptance Criteria](ACCEPTANCE_CRITERIA.md)
- [Alternative Source Research](ALTERNATIVE_SOURCE_RESEARCH.md)
- [Manifest JSON Schema](ASSET_MANIFEST.schema.json)

## Tooling

- `scripts/author_visual_library.py` — gated HTTPS acquisition, manifest/schema validation, SHA-256/source-checksum verification, image processing and integrity verification.
- `scripts/requirements-author-visual-library.txt` — pinned Pillow and JSON Schema dependencies.
- `tests/test_author_visual_library.py` — manifest, rights-gate, integrity, derivative and embedded-metadata tests.

## Safety and execution notes

- The current prototype manifest is draft.4 with 13 candidate assets across 10 authors; all remain unacquired.
- Use the `acquire` command only after rights and owner-approval gates pass; it requires `--confirm-download` and records an acquisition receipt.
- The tooling fails closed unless explicit rights flags and acquisition state are present in the manifest.
- Do not store confidential correspondence, invoices, private contact details, or unlicensed image binaries in a public repository.
- No production UI or canonical/physical data model change is part of this package.


- The manifest currently contains 13 candidate assets across 10 authors; all remain unacquired.
- GitLab CI runs the schema validation and test suite on merge requests and relevant asset-pipeline changes.

- CI job is configured for merge requests, but pipeline creation is currently blocked by GitLab account identity verification; no tests have run. After identity verification, rerun the branch pipeline and review job logs.
- Execution tracker: GitLab Work item #1 — https://gitlab.com/pavel-shubin/human-life-architecture/-/work_items/1.
