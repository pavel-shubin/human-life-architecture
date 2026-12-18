# HLA — P-07 typed-reference remaining-field gap matrix

**Version:** 0.1.0  
**Date:** 2026-12-19  
**Status:** Evidence-preparation inventory — 8/31 fields have bounded test-double evidence; 23/31 remain unexecuted  
**Package:** 2 — IAM and typed owner-reference contracts  
**Related:** PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.4.5; P07_TYPED_REFERENCE_RESOLVER_TEST_PLAN.md 0.1.1; P07_TYPED_RESOLVER_TESTDOUBLE_PROBE.md; P07_OWNER_DECISION_BATCH.md 0.1.1; ADR-010; P07-G03/P07-G09; PM-AUD-002

## 1. Purpose and evidence boundary

This matrix reconciles the 31 field-specific entries in the typed-reference registry with the existing 8-field test-double subset. It makes the remaining 23 unexecuted entries explicit and separates:

1. **Owner-policy clarification** — a finite allowlist, endpoint rule, identity contract or operation boundary is not yet sufficiently resolved.
2. **Resolver-contract evidence** — the design is sufficiently constrained to prepare a test, but no field-specific owner adapter/test fixture has been executed.
3. **Both** — policy clarification and resolver evidence are outstanding.

This is an inventory and execution-preparation artifact only. It does not approve new target kinds, owner commands, module codes, identity types, permissions, schemas or cross-module relationships. The generic resolver test doubles are not production owner resolvers.

## 2. Existing executed subset — do not recount as new evidence

The existing probe reports 100/100 synthetic assertions for these eight registry entries:

- `science.citation.target_kind/ref`
- `iam.access_grant.subject_kind/ref`
- `iam.access_grant.target_kind/ref`
- `ai.ai_suggestion.target_kind/ref`
- `search.search_document.source_kind/ref/version`
- `search.indexing_job.source_kind/ref/version`
- `public_view.public_page_projection.source_kind/ref/version`
- `admin.audit_event.actor_kind/ref`

The evidence remains limited to generic in-memory test doubles. It does not establish production resolver integration, complete IAM policy, owner-module enforcement, persistence, concurrency or runtime authorization. In particular, an exercised field's downstream command/permission/visibility policy may still remain open.

## 3. Remaining 23 registry entries

| # | Consumer field | Current registry boundary | Unresolved work | Class |
|---:|---|---|---|---|
| 1 | `content.content_entity_binding.entity_ref` | knowledge_entity K-01..K-09; Knowledge Core; entity version optional only when revision-specific | Confirm revision-binding semantics and build Knowledge Core owner-resolver fixture; no cross-module table access | Both |
| 2 | `science.scientific_profile_slot.knowledge_entity_ref` | knowledge_entity K-04/K-08 selected by node_family; Knowledge Core | Exercise exact node-family/XOR and canonical-type checks at command commit | Resolver evidence |
| 3 | `science.claim_profile.knowledge_entity_ref` | knowledge_entity K-04; Knowledge Core | Exercise K-04-only resolution, lifecycle and visibility guards | Resolver evidence |
| 4 | `science.hypothesis_profile.knowledge_entity_ref` | knowledge_entity K-04; Knowledge Core | Exercise K-04-only resolution and profile-version semantics | Resolver evidence |
| 5 | `science.argument_record.knowledge_entity_ref` | knowledge_entity K-08; Knowledge Core | Exercise K-08-only resolution and optional-reference behavior | Resolver evidence |
| 6 | `science.evidence_record.knowledge_entity_ref` | knowledge_entity K-08; Knowledge Core | Exercise K-08-only resolution and optional-reference behavior | Resolver evidence |
| 7 | `science.argument_component.claim_profile_ref` | claim_profile; Scientific Apparatus; exact profile version for immutable argument version | Specify owner response shape and test exact immutable profile-version resolution | Resolver evidence |
| 8 | `science.evidence_claim_association.claim_profile_ref` | claim_profile; Scientific Apparatus; exact claim profile/version snapshot | Specify owner response shape and test exact snapshot matching | Resolver evidence |
| 9 | `science.citation.source_entity_ref` | knowledge_entity K-07; Knowledge Core | Test source-entity owner resolver; preserve the separately approved four-kind citation target allowlist | Resolver evidence |
| 10 | `graph.relation.source_entity_ref / target_entity_ref` | knowledge_entity K-01..K-09, further constrained by relation_type endpoint rules | The exact relation_type × source-kind × target-kind matrix must be sourced from the Graph owner contract before positive vectors | Both |
| 11 | `editorial.submission.target_kind/ref` | finite candidate set retained as written; distinct from publication allowlist; immutable owner snapshot token/checksum | Reconcile exact per-kind submission eligibility and owner-issued snapshot contract; do not union with publication targets | Both |
| 12 | `editorial.publication_event.target_kind/ref` | finite candidate set retained as written; exact published snapshot/version and visibility; only learning_path directly publishable as Learning aggregate | Reconcile exact per-kind publication eligibility, owner snapshot and visibility decision | Both |
| 13 | `editorial.publication_schedule.target_revision_ref` | content_revision; Content Management; exact frozen revision ID/checksum | Test frozen revision identity/checksum and stale/missing revision denial | Resolver evidence |
| 14 | `learning.learning_step.target_kind/ref` | knowledge_entity or content_revision; pin at path publication; current availability rechecked at read | Preserve the prohibition on direct editorial publication of a step; test pinned version and current availability | Both |
| 15 | `learning.learning_progress.path_ref` | learning_path; Learning owner; path version at progress event | Test owner-local path identity and event-time version capture | Resolver evidence |
| 16 | `learning.learning_progress.step_ref` | learning_step; Learning owner; step/path version captured by progress event | Test step belongs to the referenced path version and preserves event-time snapshot | Resolver evidence |
| 17 | `iam.access_grant.scope_kind/ref` and `iam.policy_assignment.scope_kind/ref` | global/module/resource; global requires NULL; module uses registered module code; resource uses typed owner resolver | Module-code catalogue is not attached to the reviewed test contract; obtain exact registry source and exercise all three scope branches. Organization/group/tenant remain excluded | Both |
| 18 | `ai.ai_job.scenario_ref` | ai_scenario; AI Assistance; exact scenario version | Specify AI owner resolver contract and test exact scenario version, retired scenario and missing scenario | Resolver evidence |
| 19 | `ai.ai_tool_invocation.result_ref` | opaque adapter-owned artifact ref keyed by tool identity, invocation identity and checksum; no arbitrary URL/path | Define adapter response/lookup contract and test tool-version, invocation and checksum binding; do not create generic URL/path resolver | Both |
| 20 | `public_view.public_route_alias.target_kind/ref` | content_revision, knowledge_entity or learning_path; canonical route resolver; redirect history retained | Specify canonical route resolution and redirect-history behavior; ensure target is currently public/visible | Both |
| 21 | `ingest.reconciliation_result.target_kind/ref` | finite candidate kinds listed in registry; limited to importer-supported types; owner operation result | Derive exact supported kinds from importer contracts and test fingerprint-to-owner-operation binding; no generic target expansion | Both |
| 22 | `admin.audit_event.subject_kind/ref` | exactly 50 registered aggregate kinds across 12 modules; no arbitrary table/column names | Reconcile 50-kind aggregate-root registry to owner resolver routing and event-time identity snapshot | Both |
| 23 | `admin.governance_request.target_kind/ref` | relation_type, relation_group, assessment_method, role, permission, ai_scenario; delegated governance only | Define target-owner command/authorization contract per kind; prove Administration cannot write owner tables or bypass domain invariants | Both |

## 4. Owner clarification queue

The existing TR-OPEN-001..008 remain the source decision questions. This matrix sharpens the work they cover:

- **TR-OPEN-001:** citation target semantics. The four-kind target allowlist is already owner-approved; the remaining source-entity resolver and any additional citeability question must not be conflated with it.
- **TR-OPEN-002:** Editorial submission and publication allowlists remain separate; exact per-kind eligibility and snapshot contracts are needed.
- **TR-OPEN-003:** preserve Learning Path as the only directly publishable Learning aggregate; learning_step is a content target inside a path, not a publication aggregate.
- **TR-OPEN-004:** service_principal remains excluded pending an IAM-owned identity registry. The module scope codes must be read from the exact registered 12-module catalogue; do not invent them.
- **TR-OPEN-005:** the AI suggestion target set is already exercised as a test double; owner command, action permission and acceptance-time re-resolution/reauthorization remain distinct open requirements.
- **TR-OPEN-006:** reconcile the 50 aggregate audit-subject kinds to the owner registry and resolver routing.
- **TR-OPEN-007:** preserve the approved five-kind search source and public projection constraints; current visibility must be rechecked. Public route alias has its own canonical-route resolver requirement.
- **TR-OPEN-008:** tool-result artifact identity and system-process/service identity remain owner-adapter contracts; arbitrary paths and URLs are not valid substitutes.

Additional source-contract clarifications required before positive vectors are safe:

1. Graph relation-type endpoint allowlist (TR-OPEN-009 proposal; not yet an owner decision).
2. Knowledge Core K-01..K-09 node-family/lifecycle contract for each consumer field (TR-OPEN-010 proposal).
3. Scientific Apparatus claim_profile owner response and immutable-version contract (TR-OPEN-011 proposal).
4. Importer-supported target-kind catalogue and reconciliation operation receipt (TR-OPEN-012 proposal).
5. Administration governance command/permission mapping for each delegated target kind (TR-OPEN-013 proposal).

These proposed identifiers are tracking suggestions only; they are not accepted decisions and must not be represented as such until entered into the authoritative owner-decision register.

## 5. Safe execution sequence

1. Reconcile the exact 12-module registry source for module scope codes and the 50 aggregate kinds before writing positive IAM/audit-subject fixtures.
2. Resolve owner-policy clarifications for Graph, Editorial, importer and delegated governance before positive allowlist tests.
3. For already constrained fields, add one owner-adapter test double per field with exact target subtype, owner, lifecycle, visibility, authorization and snapshot/version behavior.
4. Apply the common REF-001..REF-020 vectors only where their preconditions are defined by the field's accepted contract. A blocked positive vector must be marked **not executable**, not passed.
5. Record per-field/per-vector outcomes, environment, command, seed, exit status and artifact. Keep test-double evidence separate from production/runtime evidence.
6. Reconcile the resulting evidence into the P-07 register and physical audit only when it materially changes a gate disposition.

## 6. Current disposition

- Registry inventory: 31/31 entries reconciled.
- Existing bounded test-double subset: 8/31 fields; 100/100 assertions in the prior run.
- Remaining unexecuted: 23/31 fields; no positive/negative test result is claimed for them by this matrix.
- ADR-010 remains Open; PM-AUD-002 remains Partially Addressed; P07-G03/P07-G09 remain open.
- No role/capability matrix, IdP/session/MFA, COI/SoD, emergency-access implementation, production owner adapter, schema, SQL/DDL or migration is approved by this document.
- Stage 3 remains In Progress. No P-07 gate is closed by this inventory.
