# HLA Author Visual Library 1.0 — Working Package

This directory contains research, policy, acquisition, processing, validation, integration and acceptance controls for authentic historical portraits and separately disclosed AI reconstructions. Five AI reconstruction records have been added for Boas, Vygotsky, Cassirer, Leontiev and Rubinstein; each is visibly labelled and stored as an original SVG illustration.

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
- `scripts/run_author_visual_library_intake.sh` — network-enabled operator runner for rights-cleared historical candidates with direct source file URLs. AI reconstruction assets use a separate generation/registration path and never pass through the historical acquisition gate.

## Execution status

- Manifest `1.0.0-draft.6`: 20 records across 10 authors (15 historical candidates plus 5 AI reconstructions).
- Five current candidates have a qualifying rights basis identified: Kant (CC0), Darwin (PD/PDM), Scheler (CC BY 4.0), Elias (CC0), Geertz (CC BY 4.0). Geertz's file download endpoint remains to be resolved.
- Historical candidate acquisition and visual approval are tracked per asset; AI reconstructions are tracked separately with mandatory generation provenance and disclosure. No primary portrait is approved solely by virtue of being generated.
- Boas, Vygotsky, Cassirer, Leontiev and Rubinstein have no qualifying historical image in the current research pass; the owner has authorised a distinct AI-reconstruction class for these authors, subject to disclosure and provenance.
- No permission requests or paid licences are in scope.
- Current environment cannot retrieve external image binaries; controlled acquisition must run from a network-enabled runner/workstation.
- Owner-authorised prototype UI integration is in scope for portrait display and mandatory AI reconstruction disclosure; canonical author model, SQL/DDL, migrations and production integration remain out of scope.
- GitLab CI pipeline creation/execution remains unverified; do not claim tests passed until a job actually runs.
- Execution tracker: https://gitlab.com/pavel-shubin/human-life-architecture/-/work_items/1.


## AI reconstruction records

Use `image_type: "ai_reconstruction"` only for original generated editorial illustrations. Every such record must include `generation_metadata` and the exact disclosure `AI-реконструкция`. These assets must not be described as archival photographs or carry invented photographer/archive/licence metadata. Historical rights checks remain unchanged.
