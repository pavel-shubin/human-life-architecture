# HLA Author Visual Library 1.0 — Working Package

This directory contains research, policy, acquisition, processing, validation, integration and acceptance controls for authentic historical author portraits.

## Documents

- [Free-reuse-only policy](../AUTHOR_VISUAL_LIBRARY_1.0_FREE_REUSE_POLICY.md)
- [Free-reuse source research (2026-12-19)](FREE_REUSE_SOURCE_RESEARCH_2026-12-19.md)
- [Acquisition Plan](ACQUISITION_PLAN.md)
- [Asset Pipeline Specification](ASSET_PIPELINE_SPEC.md)
- [Integration Contract](INTEGRATION_CONTRACT.md)
- [Acceptance Criteria](ACCEPTANCE_CRITERIA.md)
- [Alternative Source Research](ALTERNATIVE_SOURCE_RESEARCH.md)
- [Manifest JSON Schema](ASSET_MANIFEST.schema.json)

## Tooling

- `scripts/author_visual_library.py` — gated HTTPS acquisition, manifest/schema validation, SHA-256/source-checksum verification, image processing and integrity verification.
- `scripts/requirements-author-visual-library.txt` — pinned Pillow and JSON Schema dependencies.
- `tests/test_author_visual_library.py` — manifest, rights-gate, integrity, derivative and embedded-metadata tests.
- `scripts/run_author_visual_library_intake.sh` — network-enabled operator runner for the four rights-cleared candidates with direct source file URLs. Run with `bash scripts/run_author_visual_library_intake.sh` after installing pinned dependencies.

## Execution status

- Manifest `1.0.0-draft.5`: 15 candidate records across 10 authors.
- Five current candidates have a qualifying rights basis identified: Kant (CC0), Darwin (PD/PDM), Scheler (CC BY 4.0), Elias (CC0), Geertz (CC BY 4.0). Geertz's file download endpoint remains to be resolved.
- All candidate records remain `downloaded=false`; no local SHA-256 or derivative files exist. No primary portrait is approved.
- Boas, Vygotsky, Cassirer, Leontiev and Rubinstein have no qualifying image in the current research pass; continue only with freely reusable sources or retain initials.
- No permission requests or paid licences are in scope.
- Current environment cannot retrieve external image binaries; controlled acquisition must run from a network-enabled runner/workstation.
- Keep UI/design, author model, SQL/DDL, migrations and production integration unchanged.
- GitLab CI pipeline creation/execution remains unverified; do not claim tests passed until a job actually runs.
- Execution tracker: https://gitlab.com/pavel-shubin/human-life-architecture/-/work_items/1.
