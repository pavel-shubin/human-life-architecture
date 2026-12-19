# Package 2 — field-specific resolver evidence run 002

**Run:** HLA-PKG02-RESOLVER-EVIDENCE-002  
**Status:** PASS — 136/136 synthetic assertions  
**Environment:** CPython 3.13.5; in-memory synthetic owner-adapter doubles  
**Scope:** 12 rows classified Resolver evidence in P07_TYPED_REFERENCE_GAP_MATRIX.md  
**Execution:** Local CPython 3.13.5 harness validation and GitHub Actions run 50423686243 on exact head 4f875bf0ef3f2fbf6fcc9787e89e0e840b330288 — completed/success on CPython 3.13.18. Machine artifact: 17282652865 (SHA-256 c7d5aaf6a7c84395691b1ed341d6baaf41dd81429926d6d7c7350146fd0c45d5). This remains synthetic test-double evidence, not production owner-resolver evidence.

## Results

| Measure | Result |
|---|---:|
| Resolver-evidence-only fields exercised | 12 |
| Assertions | 136 |
| Passed | 136 |
| Failed | 0 |
| Rows still requiring policy clarification | 11 |
| Production owner adapters verified | 0 |

The 12 exercised fields are:
- Scientific profile slot → Knowledge Entity K-04/K-08
- Claim profile → Knowledge Entity K-04
- Hypothesis profile → Knowledge Entity K-04
- Argument record → Knowledge Entity K-08
- Evidence record → Knowledge Entity K-08
- Argument component → exact Claim Profile version
- Evidence–Claim association → exact Claim Profile snapshot
- Citation source → Knowledge Entity K-07
- Editorial publication schedule → frozen Content Revision ID/checksum
- Learning progress → event-time Learning Path version
- Learning progress → Learning Step/path-version relationship
- AI job → exact AI Scenario version

Vectors cover positive resolution and fail-closed rejection for wrong kind/owner/subtype, ineligible lifecycle, invisible or unauthorized targets, missing targets, owner timeout, ambiguous response, stale versions, frozen checksum mismatch, cross-path version mismatch, and preservation of historical stable references. Optional Knowledge Entity references remain absent rather than being coerced into a target.

## Interpretation and limits

- The 136/136 result applies only to synthetic test doubles for the 12 matrix rows classified Resolver evidence.
- The 11 rows classified Both remain blocked pending exact owner-policy clarification.
- The existing 8/31 fields and their historical 100/100 test-double assertions remain separate evidence; the combined synthetic test-double inventory is now 20/31 fields, not production adapter coverage.
- The K-04/K-08 candidate subtype set for scientific profile slots is checked, but the node_family-to-subtype mapping itself is not asserted because that mapping is not explicitly established in the evidence source.
- No real module API, production resolver, complete IAM permission matrix, persistent store, concurrent execution, cache race, or runtime authorization was tested.
- This run closes no P-07 gate and does not change ADR-010 or PM-AUD-002 to Passed.


## Latest exact-head rerun

GitHub Actions run 50424032703 completed/success on integrated branch head 7956eace9dc780e414b3a1423680b3b38176c2b1. Result: 136/136 assertions, 0 failures. Artifact: 17282153600. This rerun followed the merge synchronization with current main; no production owner adapters were verified.
