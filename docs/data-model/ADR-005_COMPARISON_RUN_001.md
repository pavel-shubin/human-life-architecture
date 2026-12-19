# HLA — ADR-005 isolated serializer comparison, run 001

**Version:** 0.2.0  
**Date:** 2026-12-18  
**Status:** Prototype evidence — limited synthetic harness; ADR-005 remains Open  
**Run scope:** One synthetic logical article model; no production code, database, external service or F-01 source fixture

## 1. Environment

- Python 3.13.5
- PyYAML 6.0.3
- Mistune 3.2.1
- Bleach 4.1.0
- JSON/YAML serializers implemented in an isolated temporary harness.
- Harness SHA-256: f8c204591dae93d6f4f5c63d6d4448c7fce258a275d158cd839cdd64f49aca79
- Execution result: 12 checks passed as test assertions; this includes one assertion that deliberately detects a known Option A semantic-loss defect. It does NOT mean all three formats passed round-trip.

## 2. Candidate results

| Candidate | Result | Evidence / limitation |
|---|---|---|
| A — Markdown + constrained metadata | **Round-trip failed** | The prototype parser lost Markdown link syntax and collapsed a nested paragraph into its list item. Stable identity markers were present, but this implementation did not reconstruct the complete semantic tree. |
| B — JSON block tree | **Pass on synthetic model** | JSON encode/decode preserved the complete tested object, stable IDs, nested structure, metadata and references. |
| C — Hybrid envelope | **Pass on synthetic model** | Hybrid encode/decode preserved the complete tested object, stable IDs, nested structure, metadata and references. |

Option A's failure is material: link fidelity and nested block structure are required semantics. This is a defect in the current prototype, not proof that all Markdown-based designs are unsuitable. A constrained grammar/parser revision and rerun are required before comparing A fairly.

## 3. Executed assertions

| Assertion | Result | Scope |
|---|---|---|
| A round-trip defect detection | Pass (defect reproduced) | Confirmed semantic inequality after decode |
| B JSON round-trip | Pass | One synthetic logical model |
| C hybrid round-trip | Pass | One synthetic logical model |
| Deterministic serialization | Pass | Repeated serialization of the same in-memory model |
| Stable IDs/order/nesting | Pass | JSON and hybrid candidates; A remains failed |
| Metadata/provenance/references | Pass | JSON and hybrid candidates |
| Native source byte preservation | Pass (limited) | In-memory synthetic byte sample; actual F-04 file not passed through serializers |
| Article-policy boundary | Pass (limited) | Synthetic boundary flags; actual F-02..F-06 files not parsed by harness |
| Safe rendering | Pass (limited) | One hostile HTML/URL sample sanitized with the tested allowlist |
| Malformed/unknown versions | Pass (limited) | Malformed JSON rejected; unknown schema version preserved as opaque JSON, not fully validated |
| Schema migration | Pass (limited) | Synthetic v1→v2 object transformation; no production schema migration |
| Review ergonomics | Not measured | Only output-size sanity assertion ran; no human diff/merge study |

## 4. What this run does not establish

- F-01 provenance/permission is still unconfirmed and F-01 was not used.
- F-02..F-06 repository fixture files were inspected but were not fed through the serializers as a full corpus.
- No representative corpus coverage for tables, footnotes, citations grammar, localization variants, malformed HTML matrix, media lifecycle or unknown block types.
- No property-based/fuzz testing, compatibility matrix, long-term migration chain, editor integration, merge-conflict study or performance benchmark.
- No serializer is production-ready; no canonical format is selected.
- No content payload type, database schema, SQL, DDL or migration is authorized.

## 5. Defects and next actions

1. Option A: preserve Markdown links and author markers exactly; reconstruct nested list/paragraph tree; add block identity for nested blocks; rerun the same semantic corpus.
2. Expand shared fixtures using actual synthetic F-02..F-06 file contents; keep F-01 excluded until provenance/permission is established.
3. Add property-based round-trip and malformed/unknown extension tests; verify byte-identical preservation of the actual F-04 native HTML file.
4. Separate schema-version rejection/opaque-preservation policy from simple JSON parse success.
5. Conduct a human review/diff/merge ergonomics assessment with recorded rubric and results.
6. Repeat all candidate tests under pinned dependency versions and retain machine-readable test output.

## 6. Disposition

- ADR-005: **Open**.
- PM-AUD-011: **Open**.
- Evidence classification: isolated prototype execution; partial, synthetic and non-production.
- No owner decision requested from this run because Option A has a known semantic defect and the corpus is incomplete.


## 7. Additional fixture syntax checks — 2026-12-18

Using local read-only copies transcribed from the GitLab read-back contents:
- F-02/F-03/F-04 Markdown files: YAML front matter parsed with PyYAML 6.0.3 and body parsed to a Mistune 3.2.1 AST — Pass (syntax only; not semantic serializer round-trip).
- F-05 JSON: Python JSON parser — Pass.
- F-06: quarantine marker and pre-acceptance boundary marker located — Pass (string-level check only).
- F-04 native HTML original: SHA-256 stability across two reads of the same local copy — Pass; digest `f9c56a1bf48ad6f7b65d24c83014ae47f62feff14ec2cf3de32a439bb2b10640`. This is not a GitLab blob hash or an independent source-provenance verification.

These checks increase fixture syntax confidence but do not replace the required A/B/C serializer execution over F-02..F-06.