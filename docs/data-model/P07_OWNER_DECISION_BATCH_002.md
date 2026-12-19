# HLA — P-07 concrete owner-decision batch 002

**Version:** 0.2.1  
**Date:** 2026-12-19  
**Status:** Package 5 growth-profile baseline approved by product owner; Package 2 module-owner contracts and Package 6 legal/data-owner inputs remain pending  
**Scope:** Integrated Packages 2, 5 and 6 within PR #42  
**Owner inputs recorded:** Platform scale = growing public platform; legal work = deferred as explicit blocker while independent technical work continues.

## 1. Authority and decision boundary

This batch converts the current evidence gaps into concrete, answerable decisions. It does not silently approve a module-owned API, legal conclusion, production workload, database/search engine, permission matrix, event schema or physical model. Recommendations below are proposed defaults for owner review. Product-owner approval may authorize their use in synthetic conformance tests only; it does not approve a module-owned API, resolver contract, permission matrix or production adapter. Module owners must still confirm the exact command/query contract and evidence source.

Existing owner-approved constraints in `PHYSICAL_TYPED_REFERENCE_REGISTRY.md`, `MODULE_CONTRACTS.md` and the accepted IAM/merge decisions remain authoritative; this batch does not reopen them.

## 2. Package 2 — 11 fields classified “Both”

The product owner approved all 11 recommended defaults on 2026-12-19 for synthetic conformance tests only. The defaults preserve existing finite boundaries and fail-closed behavior. Module-owner resolver contracts, exact command/query shapes and production evidence remain outstanding.

| Matrix row | Owner domain | Concrete question / required input | Recommended default for approval |
|---|---|---|---|
| `content.content_entity_binding.entity_ref` | Knowledge Core + Content Management | Is the binding to stable canonical identity or an exact revision snapshot? What resolver response carries requested/canonical identity and optional revision? | Bind to stable Knowledge Core identity; pin an exact revision only when the consuming binding is explicitly revision-specific. Resolve through Knowledge Core; no cross-module storage access; preserve historical identity and fail closed on missing/retired/hidden targets. |
| `graph.relation.source_entity_ref / target_entity_ref` | Graph & Relations + Knowledge Core | Supply the authoritative `relation_type × source K-kind × target K-kind` matrix, including denied combinations and lifecycle rules. | Do not allow all K-01..K-09 combinations by default. Graph's relation-type owner contract is authoritative; unknown or unlisted endpoint pairs deny. |
| `editorial.submission.target_kind/ref` | Editorial + target owners | Confirm the exact finite submission allowlist per target, immutable owner snapshot token/checksum, and owner resolver response. | Preserve the current finite candidate set exactly; require owner-issued immutable snapshot; do not union with or inherit the publication allowlist. |
| `editorial.publication_event.target_kind/ref` | Editorial + target owners | Confirm the separate publication allowlist, exact published snapshot/version, visibility decision and unpublish/retraction response. | Preserve the current finite candidate set exactly; only `learning_path` is directly publishable as a Learning aggregate; require current Published + visible state and exact snapshot. |
| `learning.learning_step.target_kind/ref` | Learning + Knowledge Core + Content Management | Confirm pinning at path publication and current availability behavior at read time. | Keep targets limited to `knowledge_entity` or `content_revision`; pin target version in the published path; re-check current availability/visibility on read; a step is not a direct editorial publication target. |
| `iam.access_grant.scope_kind/ref` and `iam.policy_assignment.scope_kind/ref` | Identity & Access | Provide the exact authoritative 12-module code registry and confirm module-scope resolver contract. | Retain already owner-approved scopes: global (NULL ref), module (registered code), resource (owner-resolved typed ref). Organization/group/tenant remain excluded. Unknown module codes deny. Do not invent or abbreviate codes. |
| `ai.ai_tool_invocation.result_ref` | AI Assistance + owning tool adapters | Specify adapter-owned lookup/response contract, tool identity/version, invocation identity and checksum verification. | Keep result refs opaque and adapter-owned; bind them to tool identity + invocation identity + checksum. Reject arbitrary URLs, filesystem paths and generic artifact kinds. |
| `public_view.public_route_alias.target_kind/ref` | Public Experience + target owners | Confirm canonical route resolver, alias/redirect history, current-public eligibility and stale target behavior. | Keep targets limited to `content_revision`, `knowledge_entity`, `learning_path`; resolve canonical route through owner ports; retain redirect history; deny non-public/stale targets. |
| `ingest.reconciliation_result.target_kind/ref` | Import & Data Quality + target owners | Provide importer-supported target-kind catalogue and owner-operation receipt/fingerprint binding. | Do not broaden the finite candidate list. Permit only kinds explicitly supported by importer contracts; bind result to import fingerprint and owner operation receipt; unsupported kinds deny. |
| `admin.audit_event.subject_kind/ref` | Administration & Audit + all aggregate owners | Provide/read back the authoritative 50-kind aggregate-root registry and per-owner identity/snapshot resolver routing. | Exactly the registered 50 aggregate kinds; stable opaque aggregate ID and event-time snapshot where defined; no arbitrary table/column or non-root subjects. |
| `admin.governance_request.target_kind/ref` | Administration & Audit + Graph, Science, IAM and AI owners | Confirm owner command, capability/permission and response contract for each delegated taxonomy target. | Keep the finite set: `relation_type`, `relation_group`, `assessment_method`, `role`, `permission`, `ai_scenario`. Administration may request/review and audit; the owning module alone mutates its taxonomy and enforces invariants. |

### Required owner response for each row

For each row the responsible module owner must provide: (1) APPROVE / AMEND / REJECT / DEFER; (2) exact finite target policy; (3) command/query or resolver name and request/response shape; (4) identity/cardinality/nullability and version/snapshot semantics; (5) lifecycle and visibility checks; (6) authorization boundary and fail-closed behavior; (7) authoritative source/version and accountable owner.

No positive test vector is added where a precondition remains undefined. Existing 136/136 assertions for the separate 12 Resolver-evidence rows remain synthetic test-double evidence only; they do not cover these 11 rows or establish production adapters.

## 3. Package 5 — growing public platform workload proposal

The product owner has selected **growing public platform** as the scale category. The owner explicitly approved the following as the first synthetic growth-profile benchmark baseline on 2026-12-19. This approval authorizes a deterministic synthetic corpus run only; it is not measured traffic, a forecast, an SLO, a capacity claim or production acceptance.

| Dimension | Owner-approved synthetic baseline | Execution / remaining confirmation |
|---|---:|---|
| Canonical entities | 100,000 | Execute deterministic synthetic corpus; distribution is generated, not owner-sourced |
| Relations | 1,000,000 | Execute deterministic synthetic corpus; graph skew/hot-node distribution remains a later workload refinement |
| Content revisions | 250,000 | Baseline count approved; generator's revision records are synthetic fixtures, not a full production revision model |
| Search documents | 100,000 | Execute deterministic synthetic corpus; locale is generated from fixture mix, not a production corpus |
| Registered test actors | 10,000 | Execute deterministic synthetic corpus; actor distribution does not imply an approved role/capability matrix |
| Concurrent request load | 100 sustained; 500 burst | Approved as a future load-driver profile; not executable against DB/search until engine/environment and owner adapters are pinned |
| Benchmark repeats | 5 per cold/warm phase | Approved for later engine-backed runs; synthetic corpus CI verifies deterministic generation once per run |
| Latency reporting | p50/p95/p99, throughput, errors and resource use | Metrics to collect after engine-backed tests; numeric acceptance thresholds remain unset |

**Owner decision: APPROVED (2026-12-19).** The profile is approved for synthetic corpus generation and benchmark-harness preparation. Concurrency, repeat counts and percentile reporting are approved as the intended later engine-backed test shape only. Do not interpret approval as production SLO/capacity acceptance.

Before execution, still pin an approved DB/search engine and environment manifest (CPU, RAM, storage, exact versions/configuration, schema fixture, generator version/seed). ADR-009 and search-engine selection remain open. Real ACL benchmark interpretation additionally depends on the complete owner-approved IAM matrix and owner adapters. Until those dependencies exist, only deterministic synthetic corpus generation and engine-independent harness preparation are safe.

The existing 821/821 ACL Cartesian assertions remain correctness evidence, not performance evidence.

## 4. Package 6 — legal and data-owner blockers

Owner direction: **defer legal determinations and continue independent technical work**. LDM-OPEN-011 and PM-AUD-010 therefore remain Deferred / Open.

The following inputs are not available in source-backed form and must not be inferred:
- accountable data owner for each of the 12 data domains;
- actual source systems, processing purposes, data subjects/categories, recipients/subprocessors and processing locations;
- applicable jurisdictions/target markets and controller/processor roles;
- actual copies, backups, search/index/cache/AI-provider paths and deletion/reconciliation paths;
- qualified counsel's jurisdiction-specific advice;
- owner-approved lawful-basis, retention, erasure, exception, legal-hold and derived-copy policy.

**Independent technical work allowed now:** maintain the candidate inventory as UNKNOWN/UNASSESSED; avoid introducing new personal-data fields or storage locations; preserve deny-by-default access and quarantine; minimize payloads; keep external AI transmission disabled by default; do not implement automatic retention/deletion or claim compliance without policy.

No legal conclusion, retention period, jurisdiction, consent model or erasure exception is proposed by this batch.

## 5. Gate disposition

- Package 2 / P07-G09: remains Open until the 11 module-owner contracts, resolver evidence, complete IAM boundary and production owner adapters are verified.
- Package 5 / P07-G04: remains Open until workload profile and environment are approved/pinned, benchmark and query plans are executed, numeric acceptance targets are approved, and real owner authorization boundaries are tested.
- Package 6 / P07-G06: remains Deferred / Open until source-backed data-owner mapping, qualified legal review and explicit owner-approved policy exist.
- P07-G10 remains NOT PASSED; P07-G11 is not prepared.
- No SQL, DDL, ORM schema, migration, provisioning, physical-model acceptance, main merge or deployment is authorized by this document.

## 6. Approval record

- Package 5 synthetic growth-profile baseline: **APPROVED by product owner on 2026-12-19** (first synthetic benchmark only; not SLO/capacity acceptance).
- Package 2 module-owner contracts: pending; no module-owner approval inferred.
- Package 6 legal/data-owner inputs: deferred/open by owner direction; legal determinations remain blockers.


## 7. Package 5 execution evidence

The owner-approved synthetic growth corpus was generated and independently read back successfully. GitHub Actions run 50426057069 completed/success; artifact 17284425060 contains 1,460,000 rows and its logical SHA-256 was independently verified as `ec74df05b47bf1f2f3b68412dfcfeb32ca857f69ba2786d2247ec3afd7c72461`. This does not close P07-G04: no DB/search engine, concurrency driver, EXPLAIN, latency/throughput measurement or SLO was exercised.


### Package 5 generator implementation update — 2026-12-19

- The synthetic generator now creates the approved 250,000 revision fixtures and validates their entity references, revision numbering and locale values.
- Corpus hashing uses incremental JSON encoding; the determinism assertion uses a bounded sample rather than allocating a second full-size corpus.
- This is synthetic fixture coverage only. It does not simulate concurrent requests, real ACL module adapters, DB/search queries, EXPLAIN plans or performance SLOs.


## 8. Package 2 product-owner approval — synthetic conformance only (2026-12-19)

The product owner explicitly approved all 11 recommended defaults in §2 for use as preliminary policy expectations in synthetic conformance tests.

**Authority boundary:**
- Approved: encode and test the 11 defaults as synthetic expected behavior, including narrow positive fixtures only where the test supplies an explicit synthetic allowlist/registry and the relevant preconditions.
- Not approved: any module-owner API or resolver contract; production permission matrix; real IAM/visibility/lifecycle enforcement; production owner adapter; persistence or runtime integration.
- Synthetic fixture allowlists, module codes and aggregate-root labels are test data only. They must not be represented as the authoritative HLA registries.
- Production owner adapters verified: **0**. Module-owner contracts verified: **0**.
- The 11 defaults do not close P07-G09. All module owners must still provide their own source-backed contracts and evidence.
- P07-G10 remains NOT PASSED; P07-G11 remains not prepared. No SQL, DDL, ORM schema, migration, provisioning, physical-model acceptance, main merge or deployment is authorized by this approval.

The approval is recorded as a product-owner decision for test scope, not as a substitute for the owner response required from each module domain.
