# AZH — ADR-005 corpus comparison run 002

**Version:** 0.1.0  
**Date:** 2026-12-18  
**Status:** Executed isolated evidence — all 15 fixture/candidate round-trips passed; ADR-005 remains Open  
**Scope:** Synthetic fixtures F-02..F-06; F-01 excluded

## 1. Reproduction

Run from `docs/data-model/adr005-harness/`:

```bash
python -m pip install -r requirements.txt
python serializer_harness.py
```

Environment used:
- Python 3.13.5
- PyYAML 6.0.3
- Mistune 3.2.1
- Bleach 4.1.0

Harness source SHA-256: `faa2836d41ab7a4136633c24bae93c41ce65576f3f6d4a66475b18bc10512c34`  
Generated result JSON SHA-256: `3dbff5082fb2a50ab082b5b82617153f09291b47af45451ef28557eb12d4dba6`

The harness is stored in `adr005-harness/serializer_harness.py`; dependencies are pinned in `requirements.txt`; execution guidance and limits are in `README.md`. The generated machine-readable output is committed as `adr005-harness/run-results.json`. Fixtures are read from the canonical `fixtures/adr005/` directory.

## 2. Corpus results

| Fixture | Candidate A | Candidate B | Candidate C | Fixture-specific check |
|---|---:|---:|---:|---|
| F-02 imported, accepted article | Pass | Pass | Pass | Author marker and metadata preserved |
| F-03 external author, revised article | Pass | Pass | Pass | Markdown link and nested list paragraph preserved |
| F-04 accepted article with native HTML original | Pass | Pass | Pass | Markdown editorial source and native HTML original preserved |
| F-05 comment + structured record | Pass | Pass | Pass | Correctly classified outside canonical article policy |
| F-06 raw/quarantined external HTML | Pass | Pass | Pass | Original bytes and quarantine boundary preserved |

- Round-trip matrix: **15/15 Pass**.
- Executed assertions: **51**.
- Assertion failures: **0**.
- Deterministic serialization: passed for all 15 fixture/candidate combinations.
- F-04 native original byte preservation: passed through all candidate round-trips.
- F-06 quarantine source-byte check: passed.
- Candidate A now stores the exact Markdown body with constrained YAML metadata; it does not reconstruct and rewrite the body from a lossy parsed tree. This removes the previously observed link/nested-paragraph loss mechanism in the prototype.
- Candidates B/C retain typed structural data and an exact Markdown source leaf; source/tree consistency is checked on decode.

## 3. Additional checks and limitations

Passed:
- F-02 author marker, F-03/F-04 Markdown links, and F-03 nested paragraph edge case.
- F-05/F-06 policy boundary classification; F-02/F-03/F-04 canonical article scope.
- One hostile HTML/URL sample sanitized using the pinned Bleach allowlist.
- Malformed JSON rejected.
- Unknown Option A envelope version rejected.
- Minimal synthetic v1→v2 identity/content migration smoke test.

Not established:
- F-01 provenance/permission; it remains excluded.
- Full Markdown grammar, all extension types, footnotes, tables, media lifecycle, localization variants, malformed HTML/Markdown matrix or unknown block types.
- Property-based/fuzz testing, large-corpus testing, load/performance, long migration chains or backward compatibility across deployed versions.
- Human diff/merge ergonomics; no editorial review study was run.
- Comprehensive XSS/security certification; only one hostile-rendering sample was checked.
- Production readiness of any candidate.

The migration check is only a minimal shape-preservation smoke test, not a full format migration suite. Round-trip pass applies only to the five synthetic fixtures and the assertions described above.

## 4. Disposition

- Candidate A: prototype defect corrected by exact Markdown-body preservation; current corpus checks pass.
- Candidate B: current corpus checks pass.
- Candidate C: current corpus checks pass.
- No candidate is recommended or selected by this run. Selection requires broader representative content, security and migration evidence plus owner review.
- ADR-005 remains **Open**; PM-AUD-011 remains **Open**.
- No payload type, physical schema, SQL, DDL or production migration is selected or authorized.
