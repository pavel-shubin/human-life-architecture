# AZH — typed-reference resolver contract test plan

**Version:** 0.1.1  
**Date:** 2026-12-18  
**Status:** Test design only — no production resolver or owner adapter executed  
**Related:** PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.4.5; IAM_ACCESS_CONTROL_MODEL.md 0.3.3; ADR-010; P07-G03/P07-G09; PM-AUD-002

## 1. Purpose and evidence boundary

This plan turns the accepted field-specific reference policies into a bounded resolver conformance suite. It does not implement or select an identity provider, permission matrix, resolver service, schema, table, column or cross-module FK. The resolver under test must remain an owner-module contract/adapter; consumer code must not query another module's tables directly.

The current registry has 31/31 field-specific entries. All entries are design-level contracts. This plan does not claim resolver execution or close PM-AUD-002.

## 2. Required field coverage

Each registry row must have a dedicated test fixture and owner adapter stub. The exact field inventory below is copied from the current registry and is not expanded by this plan.

1. `content.content_entity_binding.entity_ref`
2. `science.scientific_profile_slot.knowledge_entity_ref`
3. `science.claim_profile.knowledge_entity_ref`
4. `science.hypothesis_profile.knowledge_entity_ref`
5. `science.argument_record.knowledge_entity_ref`
6. `science.evidence_record.knowledge_entity_ref`
7. `science.argument_component.claim_profile_ref`
8. `science.evidence_claim_association.claim_profile_ref`
9. `science.citation.source_entity_ref`
10. `science.citation.target_kind/ref`
11. `graph.relation.source_entity_ref / target_entity_ref`
12. `editorial.submission.target_kind/ref`
13. `editorial.publication_event.target_kind/ref`
14. `editorial.publication_schedule.target_revision_ref`
15. `learning.learning_step.target_kind/ref`
16. `learning.learning_progress.path_ref`
17. `learning.learning_progress.step_ref`
18. `iam.access_grant.subject_kind/ref`
19. `iam.access_grant.target_kind/ref`
20. `iam.access_grant.scope_kind/ref and iam.policy_assignment.scope_kind/ref`
21. `ai.ai_job.scenario_ref`
22. `ai.ai_suggestion.target_kind/ref`
23. `ai.ai_tool_invocation.result_ref`
24. `search.search_document.source_kind/ref/version`
25. `search.indexing_job.source_kind/ref/version`
26. `public_view.public_page_projection.source_kind/ref/version`
27. `public_view.public_route_alias.target_kind/ref`
28. `ingest.reconciliation_result.target_kind/ref`
29. `admin.audit_event.actor_kind/ref`
30. `admin.audit_event.subject_kind/ref`
31. `admin.governance_request.target_kind/ref`

## 3. Common resolver input and result contract

For each field, the adapter test must supply:
- field contract ID and finite accepted target-kind set (or an explicit unresolved-owner-contract marker; never infer missing kinds);
- target kind and stable opaque target ID;
- expected owner module;
- expected version/snapshot mode: exact immutable identity, pinned mutable version, or explicitly optional current reference;
- synthetic owner response: found/missing, exact target type/subtype, lifecycle eligibility, canonical identity, visibility, authorization decision and version/snapshot match;
- deterministic request context and operation correlation ID.

A successful result is permitted only when every field-specific guard succeeds. Resolver exceptions, timeout, unknown kind, malformed kind/ref pair, ambiguous match, stale snapshot/version, wrong subtype, retired/ineligible state, invisible target or authorization uncertainty must deny/return unresolved without fallback.

## 4. Mandatory negative and positive vectors

| ID | Vector | Expected result |
|---|---|---|
| REF-001 | Exact allowed kind, existing target, correct owner, eligible state, visible, authorized, exact required version | Resolve |
| REF-002 | Unknown or unregistered target kind | Deny |
| REF-003 | Kind is registered globally but not allowed for this consumer field | Deny |
| REF-004 | Stable ID missing at owner | Unresolved; no fallback |
| REF-005 | ID exists but resolves to wrong target subtype/node family | Deny |
| REF-006 | Target is Retired or otherwise ineligible for this field | Deny |
| REF-007 | Target exists but current visibility denies the caller | Deny |
| REF-008 | Target exists and is visible but authorization denies the requested action | Deny |
| REF-009 | Mutable target has missing or stale pinned version/snapshot | Deny |
| REF-010 | Immutable revision/event identity is changed or does not match | Deny |
| REF-011 | Owner resolver returns multiple candidates | Deny as ambiguous |
| REF-012 | Owner adapter throws, times out or returns malformed response | Fail closed |
| REF-013 | Consumer attempts direct cross-module table access instead of owner adapter | Contract violation |
| REF-014 | Historical reference after canonical merge/redirect | Preserve original identity/snapshot; do not silently rewrite |
| REF-015 | Same target kind is allowed in another field but not in this field | Deny; no cross-field allowlist inheritance |
| REF-016 | Grant scope is global with non-NULL ref, or module/resource ref is malformed | Deny |
| REF-017 | service_principal used before IAM-owned identity registry exists | Deny |
| REF-018 | Search/public projection target is stale, unpublished or no longer visible | Deny/deindex; never serve stale visibility |
| REF-019 | AI suggestion target resolves at generation but fails re-resolution/authorization at acceptance | Deny acceptance |
| REF-020 | Retry repeats same operation and pinned target/version | Deterministic idempotent result; no alternate target |

## 5. Field-specific owner-approved invariants to preserve

- Citation targets remain exactly the four owner-approved kinds: knowledge_entity, content_revision, relation_version, publication_event.
- Submission and Publication target allowlists remain separate finite sets; no union or inheritance.
- Only learning_path is directly publishable as a Learning aggregate; learning_step and progress are not.
- IAM principal allowlist excludes service_principal pending IAM-owned identity registry.
- IAM scope kinds are exactly global, module and resource; global requires NULL ref; module uses one of the registered 12 module codes; resource requires typed owner resolution. Organization/group/tenant remain excluded.
- AI suggestion target kinds remain exactly the accepted finite nine-kind set and acceptance requires owner command plus re-resolution/reauthorization.
- Audit subjects are restricted to the 50 registered aggregate kinds; arbitrary table/column names are forbidden.
- Search source kinds remain the accepted finite five-kind set; current visibility must be rechecked.
- Public projections are restricted to current Published and visible source state.
- Tool result references remain opaque adapter-owned artifact references keyed by tool identity, invocation identity and checksum; arbitrary URLs/paths are forbidden.

## 6. Execution and evidence requirements

1. Build fixture vectors only from the exact registry row and accepted owner policy; unresolved candidate sets remain explicitly blocked, not guessed.
2. Implement test doubles for owner adapters; test doubles must not be represented as production resolver implementations.
3. Run each applicable vector against each applicable field; retain per-field/per-vector machine results.
4. Add authorization cases for deny-overrides-allow, active session/account, immediate revocation/expiry and policy version pinning using accepted IAM-02 semantics.
5. Keep COI/SoD, emergency access, IdP/session/MFA and exact action-to-role mapping as separate ADR-010 owner gates where the matrix is not yet approved.
6. Record adapter identity, version, command, runtime, test seed, exit status and raw output. No gate closes on plan or test-double success alone.

## 7. Disposition

- Field inventory coverage: 31/31 identified from registry.
- Test vectors: designed, not executed.
- Production owner resolvers: not implemented/verified.
- ADR-010 complete permission matrix: Open.
- P07-G03/P07-G09 and PM-AUD-002: Open / Partially Addressed as applicable.
- No schema changes, new tables/columns, cross-module FKs, SQL/DDL or migrations approved.


## P-07.5 WS-2 bounded typed-reference resolver test-double run — 2026-12-18

- Added `p07-resolver/typed_resolver_testdouble_probe.py`, machine result `typed-resolver-run-001.json` and report `P07_TYPED_RESOLVER_TESTDOUBLE_PROBE.md`.
- Executed generic owner-adapter test doubles for **8/31 fields** with explicit finite owner-approved policies: Citation target, IAM grant subject/target, AI suggestion target, Search document/indexing sources, Public projection source and audit actor.
- **100/100 synthetic assertions Pass** across allow/deny, missing reference/target, wrong owner resolution/type, lifecycle eligibility, visibility, authorization, ambiguity, adapter timeout and exact version pinning where required.
- Remaining **23/31 fields are blocked from this executable subset**; their policy/resolver detail was not inferred. The exact registered module-code catalogue was not present in the reviewed contract, so no positive module scope was invented.
- This is test-double evidence only, not production owner resolvers or full authorization. PM-AUD-002 remains Partially Addressed; ADR-010 remains Open.
