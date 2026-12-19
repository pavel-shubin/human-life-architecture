# HLA — integrated P-07 closure execution plan

**Date:** 2026-12-19  
**Status:** Active execution plan; no gate closure or physical-model acceptance implied  
**Scope:** Consolidate the remaining Package 2, Package 5 and Package 6 work with dependent P-07 gates and the final physical audit.  
**Authority:** Execution coordination only. Normative physical-model specifications, owner decisions and independent gate criteria remain authoritative.

## 1. Execution principle

Packages 2, 5 and 6 are managed as one coordinated closure stream with a shared evidence ledger and one integrated audit checkpoint. Their evidence is not conflated: each package retains its own owner, dependency, acceptance criteria and fail-closed boundary.

The work is parallelized where independent. Package 5 consumes Package 2 authorization contracts; Package 6 supplies privacy constraints to event, audit, backup and projection design. Package 4 database evidence and Package 3 event decisions remain linked dependencies. P07-G10 cannot pass while any blocking finding or required gate remains unresolved. P07-G11 starts only after G10 passes.

## 2. Verified baseline

The following facts were read from canonical HLA main on 2026-12-19:

| Area | Verified state | Evidence boundary |
|---|---|---|
| Project stage | Stage 3 In Progress; logical model 0.3.0 Accepted; physical model 0.18.9 Draft | PostgreSQL remains a candidate; ADR-009 Open |
| Package 2 / typed refs | 31/31 registry rows reconciled; 8/31 fields have 100/100 historical generic test-double assertions; 23/31 remain unexecuted | PR #22 merged; no production owner adapters or complete permission matrix |
| Package 2 / bounded extension | 12 rows classified Resolver evidence in the 23-row gap matrix; 11 rows classified Both and require owner-policy clarification | This branch adds candidate-policy test doubles for the 12 resolver-evidence-only rows; not owner-contract approval |
| Package 5 | PR #25 merged; 821/821 synthetic ACL Cartesian assertions passed | Correctness only; no representative workload, DB/search EXPLAIN, p50/p95/p99, SLO or production IAM |
| Package 6 | PR #26 merged; 12 data domains × 9 candidate locations = 108 rows | All 108 remain UNASSESSED; zero source-backed mappings, zero legal decisions and zero retention periods |
| Package 3 dependency | 31 candidate event families / 141 candidate consumer rows | All 141 deferred for owner review; EVT-OPEN-001..008 remain Open |
| Package 4 dependency | PR #29 tests 60/60 candidate local FK constraints in isolated SQLite/PostgreSQL probes | PR #29 remains open/unmerged by prior owner instruction; no complete schema validation |
| P07-G08 | Passed at bounded documentation/render scope: 9/9 Mermaid blocks; 63/63 ER entities mapped; 56 relationship lines reconciled | Not database relationship validation |
| Final audit | PHYSICAL_MODEL_AUDIT 1.11.8 and review report 1.2.32 remain NOT PASSED | PM-AUD-001..012 must be reconciled; P07-G10 not passed; G11 not prepared |

## 3. Coordinated workstreams

### WS-A — Package 2: typed-reference and authorization closure

1. Execute field-specific synthetic resolver probes for the 12 rows classified Resolver evidence in P07_TYPED_REFERENCE_GAP_MATRIX.md.
2. Preserve the 11 rows classified Both as blocked until module owners provide finite target policy, identity/cardinality/nullability, version/snapshot, lifecycle/visibility, authorization, resolver request/response and fail-closed semantics.
3. Reconcile the authoritative 12-module code registry and 50 aggregate-kind registry before positive module-scope or audit-subject vectors.
4. Do not promote candidate fixtures to owner-approved contracts. Do not invent Graph endpoint matrices, Editorial submission/publication allowlists, importer kinds, governance commands, service-principal identity or AI tool artifact contracts.
5. Keep complete action × resource × scope × subject × state × context permissions, SoD/COI, emergency access, IdP/session/MFA, revocation/cache races and runtime owner enforcement open until evidence exists.

**Exit:** 31/31 field dispositions explicit; all executable candidate-only probes reproducible; remaining owner-contract gaps named; real owner adapters and authorization evidence separately verified or explicitly blocked.

### WS-B — Package 5: workload, search and ACL performance

1. Preserve PR #25's 821/821 correctness evidence as synthetic-only.
2. Obtain owner approval for scenario priority, data volumes/distributions, language/query mix, read/write and public/protected ratios, concurrency/bursts, cache assumptions, visibility/revocation frequency and numeric acceptance targets.
3. Pin a runnable database/search environment only after ADR-009/ADR-011 owner decisions; record exact versions, CPU/RAM/storage, configuration, seed and schema fixture.
4. Then execute correctness against the approved IAM contract, query plans/EXPLAIN, repeated cold/warm measurements, p50/p95/p99, throughput, errors, resource use, index size and revocation/visibility race cases.
5. Do not turn the 821 synthetic assertions into performance claims or invent SLOs.

**Exit:** approved workload profile, pinned environment, reproducible DB/search benchmark artifacts, ACL correctness against real owner boundaries, query plans and explicit ADR-011 recommendation/decision.

### WS-C — Package 6: data-owner facts and privacy/legal policy

1. Keep the existing 12 × 9 crosswalk and all 108 rows UNASSESSED until data owners confirm actual systems, flows, locations, purposes, recipients/subprocessors, access boundaries, copies, backups and deletion paths with source evidence.
2. Obtain accountable data-owner assignments for all 12 domains.
3. Obtain jurisdiction-specific qualified legal review based on confirmed facts and relevant agreements.
4. Only then prepare explicit owner-approved decisions for lawful basis/purpose, retention triggers/schedules, erasure/rectification, exceptions, legal holds, audit retention, backup expiry and derived projection cleanup.
5. Keep retention/erasure jobs and dependent event/backup behavior disabled or explicitly deferred until the policy is accepted.

**Exit:** source-backed domain/location/flow inventory, accountable owner mapping, qualified legal opinion, owner-approved policy and testable lifecycle requirements.

### WS-D — dependent P-07 gates and integrated audit

- Package 3 / P07-G05: reconcile event family and edge decisions with owner commands, authorization and privacy/retention dependencies. No event schemas or edges are inferred.
- Package 4 / P07-G02/G07: preserve isolated FK evidence; complete full candidate-model validation, cross-engine comparison and concurrency evidence after environment/engine decisions. PR #29 is not merged by this plan.
- P07-G01: keep content format Open until remaining property/fuzz, migration/backward compatibility and owner selection evidence is complete.
- P07-G08: retain Passed documentary/render scope unless its source diagrams/registry change.
- P07-G09: combine Package 2 field-level dispositions with real owner adapter/visibility evidence.
- P07-G10: rerun PM-AUD-001..012 only after evidence is reconciled; no overall Passed while blocking gates remain.
- P07-G11: prepare physical-model acceptance only after G10 Passed; requires separate explicit owner acceptance.

## 4. External input register

P07_OWNER_LEGAL_INPUTS_THREE_STREAMS.md is the canonical decision-ready request pack. It identifies required module owners, data owners, workload approver and qualified legal counsel, and includes response templates. No recipients or accountable individuals are identified in the repository, so this plan does not send messages or claim consultation occurred.

Minimum external inputs:
- Package 2: named module-owner responses for the 11 policy-clarification rows and authoritative registries/contracts.
- Package 5: approved representative workload, operational environment facts and acceptance targets.
- Package 6: named data owners, source-backed processing facts, applicable jurisdiction facts and qualified legal review.
- Cross-cutting: owner dispositions for event edges and remaining physical-model decisions.

## 5. Safety and acceptance boundaries

- No production SQL, DDL, ORM schema, migrations or provisioning.
- No database/search engine, content format, permission matrix, event schema/edge, workload SLO or privacy/legal policy is selected by inference.
- No P-07 gate is closed by this coordination plan or by synthetic test-double success.
- PR #29 remains open/unmerged unless the owner separately changes that instruction.
- HLA main, local files and public deployment are not changed by this plan.
- All changes are isolated to the integrated work branch and proposed through one PR.

## 6. Completion report format

The final execution report will separate:
1. work actually executed and exact test evidence;
2. artifacts committed/read back and CI results;
3. owner/legal inputs received (or not received);
4. gate-by-gate Passed / Open / Deferred / Blocked status;
5. PM-AUD-001..012 dispositions;
6. remaining owner decisions and conditions to resume;
7. explicit statement on whether physical-model acceptance and production implementation are authorized.

**Current overall disposition:** PARTIAL / BLOCKED BY EXTERNAL OWNER AND LEGAL INPUTS. Stage 3 remains In Progress; physical model remains Draft; physical audit remains NOT PASSED.


## 7. Package 2 execution checkpoint — resolver evidence run 002

A local harness validation was executed against the 12 rows classified Resolver evidence in the current gap matrix.

- Run: HLA-PKG02-RESOLVER-EVIDENCE-002.
- Environment: CPython 3.13.5; in-memory synthetic owner-adapter doubles.
- Result: **136/136 assertions passed; 0 failed**.
- Coverage: 12 field-specific candidate policies; 11 rows classified Both remain blocked.
- Combined bounded synthetic test-double inventory: 20/31 fields (the historical 8-field / 100-assertion run plus this 12-field / 136-assertion run).
- Production owner adapters verified: 0.
- GitHub Actions run 50423686243 on exact head 4f875bf0ef3f2fbf6fcc9787e89e0e840b330288: completed/success on CPython 3.13.18; 136/136 assertions passed, 0 failed; artifact 17282652865. The local CPython 3.13.5 run also passed.
- Gate disposition: no P-07 gate closed; ADR-010 remains Open and PM-AUD-002 remains Partially Addressed.

Read-back artifacts:
- P07_PACKAGE_02_RESOLVER_EVIDENCE_002.md
- p07-resolver/package02_remaining_resolver_probe.py
- p07-resolver/package02-resolver-evidence-summary-002.json

This is candidate-policy test-double evidence only. It does not approve owner contracts, fill the complete permission matrix, or replace runtime adapter verification. The first CI attempts exposed and corrected Markdown code-span normalization and an omitted explicit ambiguity guard; the final exact-head run above is green.


### Latest exact-head CI rerun

GitHub Actions run 50424032703 on head 7956eace9dc780e414b3a1423680b3b38176c2b1 completed successfully; 136/136 new Package 2 assertions passed, 0 failed; artifact 17282153600. This is synthetic-only evidence. Subsequent merge synchronization preserved the main-branch homepage change and the integrated P-07 files.


## 8. Decision support for remaining execution — 2026-12-19

See [P07_EXECUTION_OPTIONS_AND_SEARCH_ENGINE_EVALUATION.md](P07_EXECUTION_OPTIONS_AND_SEARCH_ENGINE_EVALUATION.md) for the comparative PostgreSQL FTS / OpenSearch / optional Meilisearch / hybrid benchmark matrix and execution variants for Packages 2, 3, 4, 5, 6, ADR-005, ADR-010, P07-G10 and P07-G11.

Recommended benchmark scope is PostgreSQL FTS baseline plus OpenSearch challenger; Meilisearch remains optional and requires a product-relevant justification. This is approval to prepare/compare candidates only, not an engine or stack selection. All package boundaries and external-owner/legal dependencies remain unchanged. No P-07 gate is closed by this decision brief.
