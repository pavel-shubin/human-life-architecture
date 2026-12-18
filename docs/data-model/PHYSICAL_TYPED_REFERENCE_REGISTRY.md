# AZH — реестр типизированных межмодульных ссылок

**Документ:** AZH-PHYSICAL-TYPED-REFERENCE-REGISTRY  
**Версия:** 0.4.5  
**Дата:** 2026-12-17  
**Статус:** Draft — eight owner allowlist decisions accepted at design level; resolver evidence and contract review remain open  
**Основание:** PHYSICAL_DATA_MODEL.md 0.18.5; PHYSICAL_ENFORCEMENT_DESIGN.md 0.1.1; PHYSICAL_INTEGRITY_MATRIX.md 0.5.0; MODULE_CONTRACTS.md 1.0.6; REQUIREMENTS.md 1.0.0; WORKFLOWS.md 1.0.5.

## 1. Правила

- Каждое поле имеет собственный конечный набор target kinds. Общего универсального polymorphic target registry нет.
- target_kind — стабильный код типа, target_ref — стабильный ID владельца. Свободные имена таблиц, SQL identifiers и произвольные kind strings запрещены.
- Consumer обращается к owner module resolver; resolver проверяет существование, точный тип, canonical identity, lifecycle eligibility, visibility, authorization и, если требуется, snapshot/version.
- Неизвестный kind, неоднозначный resolver, timeout, stale snapshot или недостаточные права означают fail-closed.
- Cross-module FK и каскадное удаление запрещены. Dangling refs попадают в reconciliation; автоматическое переназначение запрещено.
- Исторические записи сохраняют первоначальный stable reference и snapshot. Canonical redirect после merge не переписывает историю.
- Этот реестр задаёт проектный контракт, а не DDL. Финальные разрешения для публикации, доступа и AI-context должны совпасть с permissions matrix соответствующего этапа.

## 2. Field-specific registry

| Consumer field | Candidate finite target kinds | Owner resolver | Snapshot/version | Status |
|---|---|---|---|---|
| content.content_entity_binding.entity_ref | knowledge_entity (K-01..K-09) | Knowledge Core | Optional entity version when binding is revision-specific; binding belongs to content revision scope | Candidate — narrow |
| science.scientific_profile_slot.knowledge_entity_ref | knowledge_entity restricted to K-04/K-08 according to node_family | Knowledge Core | Current canonical type at command commit; slot version local | Candidate — constrained by XOR |
| science.claim_profile.knowledge_entity_ref | knowledge_entity restricted to K-04 | Knowledge Core | Stable entity ref; profile_version local | Candidate — constrained |
| science.hypothesis_profile.knowledge_entity_ref | knowledge_entity restricted to K-04 | Knowledge Core | Stable entity ref; profile_version local | Candidate — constrained |
| science.argument_record.knowledge_entity_ref | knowledge_entity restricted to K-08 | Knowledge Core | Stable entity ref; record version local | Candidate — optional |
| science.evidence_record.knowledge_entity_ref | knowledge_entity restricted to K-08 | Knowledge Core | Stable entity ref; record version local | Candidate — optional |
| science.argument_component.claim_profile_ref | claim_profile | Scientific Apparatus | Exact profile version required for immutable argument version | Candidate — owner-local resolver |
| science.evidence_claim_association.claim_profile_ref | claim_profile | Scientific Apparatus | Exact claim profile/version snapshot required | Candidate — owner-local resolver |
| science.citation.source_entity_ref | knowledge_entity restricted to K-07 | Knowledge Core | Stable source identity; source profile version separately addressable | Candidate — constrained |
| science.citation.target_kind/ref | exactly knowledge_entity, content_revision, relation_version, publication_event | respective owner: Knowledge Core, Content, Graph, Editorial | Snapshot/version required for mutable targets; immutable event/revision IDs are version-bound | Owner-approved finite allowlist; resolver evidence pending |
| graph.relation.source_entity_ref / target_entity_ref | knowledge_entity (K-01..K-09, then relation_type endpoint restrictions) | Knowledge Core | Stable identity; validate node type and lifecycle at relation command; relation_version stores endpoint snapshot refs | Candidate — constrained by relation type |
| editorial.submission.target_kind/ref | retain the finite candidate set exactly as listed; no expansion; submission allowlist remains distinct from publication allowlist | respective owning module | Mandatory owner-issued immutable snapshot token/checksum at submission | Owner-approved finite allowlist; resolver evidence pending |
| editorial.publication_event.target_kind/ref | retain the finite candidate set exactly as listed; no expansion; only learning_path is a directly publishable Learning aggregate | respective owning module | Mandatory exact published snapshot/version and visibility decision | Owner-approved finite allowlist; resolver evidence pending |
| editorial.publication_schedule.target_revision_ref | content_revision | Content Management | Exact frozen revision ID/checksum | Candidate — narrow |
| learning.learning_step.target_kind/ref | knowledge_entity, content_revision; step itself is not a direct editorial publication target | Knowledge Core / Content | Pin target version when path version is published; current availability rechecked at read | Owner policy aligned; resolver evidence pending |
| learning.learning_progress.path_ref | learning_path | Learning | Path version at progress event; stable path identity in current summary | Candidate — owner-local |
| learning.learning_progress.step_ref | learning_step | Learning | Step version/path version captured by progress event | Candidate — owner-local |
| iam.access_grant.subject_kind/ref | user_account only; service_principal excluded pending IAM-owned identity registry | Identity & Access | Principal identity stable; grant validity interval recorded | Owner-approved finite allowlist; resolver evidence pending |
| iam.access_grant.target_kind/ref | role, permission | Identity & Access | Exact target version_no required; role version resolves to exact pinned permission versions | Constrained by approved Role XOR Permission and IAM-02-OPEN-01 |
| iam.access_grant.scope_kind/ref and iam.policy_assignment.scope_kind/ref | global, module, resource | IAM scope resolver + relevant owner resolver | global => NULL ref; module => registered module code; resource => stable typed ref resolved by owning module | Owner-approved taxonomy 2026-12-18; organization/group/tenant excluded |
| ai.ai_job.scenario_ref | ai_scenario | AI Assistance | Exact scenario version | Candidate — owner-local |
| ai.ai_suggestion.target_kind/ref | exactly knowledge_entity, content_item, content_revision, relation, claim_profile, hypothesis_profile, argument_record, evidence_record, learning_path | respective owner | Exact context snapshot and source versions required; acceptance re-resolves and reauthorizes | Owner-approved finite allowlist; owner command required |
| ai.ai_tool_invocation.result_ref | opaque adapter-owned artifact reference keyed by tool identity, invocation identity and checksum; no arbitrary URL/path/artifact kinds | owning tool adapter / AI Assistance | Tool version, invocation ID and result checksum | Owner policy accepted; adapter resolver contract pending |
| search.search_document.source_kind/ref/version | exactly knowledge_entity, content_revision, relation, learning_path, publication_event | source owner | Mandatory source version + visibility watermark; current visibility rechecked | Owner-approved finite allowlist; resolver evidence pending |
| search.indexing_job.source_kind/ref/version | same exact finite source kinds as search_document | source owner | Mandatory monotonic source version | Owner-approved finite allowlist; resolver evidence pending |
| public_view.public_page_projection.source_kind/ref/version | exactly content_revision, knowledge_entity, relation, learning_path, publication_event; current Published and visible state only | source owner | Mandatory source version, publication snapshot and visibility version | Owner-approved finite allowlist; resolver evidence pending |
| public_view.public_route_alias.target_kind/ref | content_revision, knowledge_entity, learning_path | respective owner | Current canonical route resolver; redirect history retained | Candidate — distinct from entity_alias |
| ingest.reconciliation_result.target_kind/ref | knowledge_entity, content_item, content_revision, relation, claim_profile, hypothesis_profile, argument_record, evidence_record, learning_path | respective owner | Import record fingerprint + owner operation result | Candidate — limited to importer-supported types |
| admin.audit_event.actor_kind/ref | user_account, system_process; service_principal excluded pending IAM identity registry | IAM / registered system-process resolver | Immutable actor identity snapshot | Owner-approved actor-kind policy; resolver evidence pending |
| admin.audit_event.subject_kind/ref | exactly the 50 registered aggregate kinds across the 12 modules; no arbitrary table/column names | aggregate owner registry | Stable opaque aggregate ID; event-time display snapshot optional | Owner-approved finite allowlist; resolver evidence pending |
| admin.governance_request.target_kind/ref | relation_type, relation_group, assessment_method, role, permission, ai_scenario | Graph, Science, IAM, AI owners | Target version and requested change snapshot | Candidate — delegated governance only; admin never writes target tables |

### 2.1 Owner-approved IAM scope semantics — 2026-12-18

The owner approved exactly three scope kinds: global, module and resource. Global scope MUST carry NULL scope_ref. Module scope uses one of the registered 12 module codes. Resource scope carries a stable typed reference and is resolved by the owning module; the resolver checks exact type, lifecycle eligibility, visibility and authorization. Malformed kind/ref pairs, unknown module codes, unresolved/stale resource references and insufficient authorization fail closed. No organization/group/tenant scope is implied. The subject principal allowlist is a separate decision: service_principal identity remains unresolved under TR-OPEN-004.

## 3. Excluded targets and prohibited behavior

1. Arbitrary database table names, SQL identifiers, URLs or free-form target_kind values.
2. Direct cross-schema FK or direct consumer writes into owner storage.
3. Unversioned references to mutable editorial snapshots, scientific assessments or AI context where exact version affects meaning.
4. Implicit target kinds such as approved research record, Learning Activity, service or system unless represented by an explicit registered contract and stable identity.
5. Automatic target rewrite after entity merge; preserve source ID and historical snapshot.
6. Treating public_route_alias as a Knowledge Core entity alias.
7. Treating Administration & Audit as owner of relation groups, scientific methods, IAM permissions or AI scenarios.
8. Allowing a target kind in a citation/submission/AI field merely because another field allows it.

## 4. Historical owner-decision questions (superseded by §11)

The following table is retained as a decision history only. All eight questions were answered by the owner on 2026-12-18 in §11; they are not currently open owner decisions. Resolver implementation and evidence remain open independently.

## 4. Historical questions (resolved by §11); not an active gate

| ID | Question | Required resolution |
|---|---|---|
| TR-OPEN-001 | Which exact target types are citeable by science.citation? | Confirm whether the four candidate kinds are complete; specify whether individual scientific records/assessments are citeable independently of their canonical node. |
| TR-OPEN-002 | Which exact target types are editorially submittable and publishable? | Separate submission target allowlist from publication target allowlist; approve policy per target type and workflow. |
| TR-OPEN-003 | Are Learning Paths the only Learning objects eligible for editorial publication? | Confirm no other Learning aggregate is a publication target; do not invent an Activity entity. |
| TR-OPEN-004 | What are the registered IAM principal kinds and service-principal identity? | Scope taxonomy is owner-approved (global/module/resource); define service-principal ownership, stable identity and resolver contract before allowing it as an active grant subject. Organization/group/tenant scope remains excluded. |
| TR-OPEN-005 | Which targets may AI suggestions address? | Approve proposal target families and exact owner commands/permissions; AI never writes canonical targets directly. |
| TR-OPEN-006 | What is the complete aggregate-root registry for audit subjects? | Derive from the final 12-module physical inventory; avoid arbitrary table-level audit subjects. |
| TR-OPEN-007 | What are supported indexable/public projection source kinds? | Reconcile with publication and visibility policy; exclude private or non-public states. |
| TR-OPEN-008 | What stable identity represents a service principal/system process and tool result artifact? | Specify registry/adapter contracts before implementation. |

## 5. Required contract tests (design only)

For every registry row: allowed kind resolves; disallowed kind rejected; missing target rejected; wrong canonical subtype rejected; retired/ineligible target rejected; stale snapshot rejected; insufficient permission rejected; owner timeout fails closed; merge does not rewrite historical refs; duplicate/replayed commands remain idempotent. Tests are planned, not executed.

## 6. Gate

This registry remains Draft pending owner resolver implementation, authorization/visibility checks and executable contract evidence. TR-OPEN-001..008 owner decisions are recorded in §11 and are no longer open owner questions. PM-AUD-002 remains Partially Addressed until resolver behavior and tests are verified. No SQL/DDL/migrations are authorized.

## 7. Merge-aware reference contract (Draft)

`PHYSICAL_CORRECTIVE_DESIGN.md` 0.1.0 defines the common merge behavior for the field registry above. For every typed reference, preserve the original stable ID and event-time snapshot. Knowledge Core resolution may return the current canonical target separately, but does not rewrite consumer storage. A mutable current reference can be retargeted only through its owning module command, after type/permission/lifecycle validation, with a new aggregate version and provenance/transition record.

Field-specific dispositions are defined in the corrective design for Content bindings; Science profiles, argument/evidence associations and citations; Graph endpoints; Editorial submissions/publications; Import staging; Search/Public projections; Learning steps/progress; AI context/suggestions; IAM resource grants; and Public route aliases. Derived projections are invalidated/rebuilt. Historical editorial, scientific, progress and AI snapshots remain pinned. Conflicts or unsafe semantics fail closed and require reconciliation.

This historical crosswalk predates the owner decisions in §11. The finite allowlists are now owner-approved at design level; owner resolver/permission enforcement and tests remain open. PM-AUD-002 remains Partially Addressed.

## 8. Owner-approved merge policy overlay — 2026-12-17

CD-OPEN-002 and CD-OPEN-004 are Accepted by owner. Merge compatibility defaults to exact same node_type K-01..K-09; cross-type merges are prohibited unless a separately reviewed compatibility rule is approved. No consumer reference is automatically retargeted. Historical refs and snapshots remain immutable. A current mutable reference may be changed only by its owning module command, with authorization, lifecycle/type/visibility validation, a new aggregate version and provenance/transition history. Knowledge Core resolution may return requested and canonical IDs separately; it does not rewrite consumer storage.

Merge eligibility fails closed for published, retracted, protected, legally held or policy-unclear entities (CD-OPEN-008). Unresolved semantics require review/reconciliation. Search/Public projections are invalidated/rebuilt; AI suggestions are revalidated; Editorial/Science/Learning historical snapshots remain pinned. These owner decisions do not close TR-OPEN-001..008: exact field-specific target-kind sets, permission matrices and per-field applicability remain pending contract reconciliation. PM-AUD-002 remains Partially Addressed.

## 9. P-05 — field-specific resolver contract

Owner accepted the P-05 common typed-reference rules (LSM-XW-022), option A. For every field the final registry row must declare: field identity; allowed target_kind set; target owner and resolver; requested identity semantics; exact version/snapshot requirement; lifecycle eligibility; visibility rule; authorization capability/scope; missing/ambiguous/stale/timeout behavior; historical-reference behavior; and future test IDs.

Resolver execution belongs to the target-owning module. Unknown kind, wrong subtype, absent or ambiguous target, stale snapshot, owner timeout/unavailability, policy uncertainty or insufficient permission fails closed. A resolver may return requested identity and canonical identity separately after merge; it must not mutate consumer references. Historical references and snapshots remain pinned. Current mutable reference changes require the consumer owner command, authorization, a new version and provenance evidence.

This common contract does not itself define the allowlists; the owner-approved finite policies are in §11. Service-principal remains excluded. Cross-document implementation evidence and contract tests remain open. PM-AUD-002 is not closed by this addendum; no new field/table or cross-module FK is approved.

## 10. P-06 — typed-reference field reconciliation

The field-specific registry contains **31 candidate reference fields**. Exact field-name comparison with PHYSICAL_ER_REGISTRY.md §4 confirms TR-001..TR-031 match one-to-one. The eight TR-OPEN-001..008 entries are policy decisions, not field rows; they are deliberately not counted as typed-reference contracts.

All 31 entries remain design-level contracts, not production-implemented resolvers. Owner target-kind decisions are recorded in §11. Target-version/snapshot semantics, visibility and authorization enforcement, missing/ambiguous/stale behavior and executable evidence must still be completed per field. Unknown kinds, wrong subtypes, unresolved/stale targets, resolver failure and authorization uncertainty fail closed.

TR-OPEN-004 owner decision is complete: service_principal is excluded pending IAM-owned identity registry; global/module/resource scopes remain approved. TR-OPEN-001..008 owner decisions are resolved in §11. This registry remains Draft pending resolver implementation/evidence; no new target kind, table, column or cross-module FK is authorized.

## 11. P-06 — owner-approved resolution of TR-OPEN-001..008 (2026-12-18)

This section supersedes the open-decision disposition in §4 and §10. Owner accepted all eight recommended decisions A. The finite target policies are normative for this design baseline:

1. **TR-OPEN-001 — Citation:** `science.citation.target_kind` permits exactly `knowledge_entity`, `content_revision`, `relation_version`, `publication_event`. Each target is resolved by its owner; mutable targets require exact version/snapshot; immutable revision/event identities remain version-bound. No standalone scientific record/assessment target is added.
2. **TR-OPEN-002 — Submission vs Publication:** keep separate finite allowlists; no union or inheritance. Retain the current candidate sets in §2 rows for `editorial.submission.target_kind/ref` and `editorial.publication_event.target_kind/ref`, without expansion. Each path applies its own snapshot, publication and visibility checks.
3. **TR-OPEN-003 — Learning:** only `learning_path` is directly eligible for editorial publication. `learning_step` and learner progress are not publication targets.
4. **TR-OPEN-004 — IAM principal/scope:** `service_principal` is disallowed as an active grant subject until an IAM-owned stable identity registry and resolver are approved. Scope remains exactly global/module/resource; organization/group/tenant are excluded.
5. **TR-OPEN-005 — AI suggestions:** retain the finite nine-kind set in §2: `knowledge_entity`, `content_item`, `content_revision`, `relation`, `claim_profile`, `hypothesis_profile`, `argument_record`, `evidence_record`, `learning_path`. Acceptance/rejection requires the target owner's authorized command; AI never writes canonical domain data.
6. **TR-OPEN-006 — Audit subjects:** only the 50 registered aggregate kinds are valid audit subjects. Arbitrary tables, columns and non-root records are excluded.
7. **TR-OPEN-007 — Search/Public:** retain the five finite source kinds in §2: `knowledge_entity`, `content_revision`, `relation`, `learning_path`, `publication_event`. Public projections expose only current Published and visible source state; stale/private/unauthorized states fail closed.
8. **TR-OPEN-008 — System/tool identity:** `system_process` is a registered actor kind. Tool results are opaque adapter-owned artifact references keyed by tool identity, invocation identity and checksum; arbitrary URL/path/artifact kinds are forbidden. `service_principal` remains deferred under TR-OPEN-004.

These decisions close owner-decision questions, not resolver implementation or test evidence. All 31 field rows remain subject to owner resolver, authorization, lifecycle/visibility, stale/ambiguous/timeout behavior and future contract tests. Registry remains Draft pending those checks. No new reference fields, tables, columns or cross-module FKs are approved.

## 12. P-06 cross-document normalization — 2026-12-18

Sections 2–10 have been reconciled to the owner decisions in §11. Any earlier wording that labels TR-OPEN-001..008 as unresolved is historical and superseded. The eight decision questions are closed at design level; the registry itself remains Draft because resolver contracts, authorization/visibility behavior and executable contract evidence are not yet implemented or verified. All 31 field-specific reference rows remain in place.
