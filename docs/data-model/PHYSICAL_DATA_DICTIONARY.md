# AZH — физический словарь данных и mapping каталога

**Документ:** AZH-PHYSICAL-DATA-DICTIONARY  
**Версия:** 0.13.7  
**Дата:** 2026-12-18  
**Статус:** Draft — candidate mapping; not approved for DDL  
**Основание:** PHYSICAL_DATA_MODEL.md 0.18.9; ENTITY_CATALOG.md 1.0.0; DATA_DICTIONARY.md 0.2.0; LOGICAL_DATA_MODEL.md 0.3.0; MODULE_CONTRACTS.md 1.0.6.

## 1. Назначение и ограничения

Документ уточняет физические типы и отображение каталога в PostgreSQL-кандидат. PostgreSQL остаётся кандидатом (ADR-009 Open); формат тела контента остаётся Open (ADR-005). Это не SQL/DDL и не разрешение на миграции. Имена таблиц и типы являются кандидатами до закрытия архитектурных gates.

Все 101 записи каталога сопоставлены с таблицей, подчинённой записью, value object, projection, storage port либо явным Deferred. Каталожная запись не обязана иметь отдельную таблицу.

## 2. Типовой профиль

| Логический тип | Физический кандидат | Nullability / правило |
|---|---|---|
| Internal ID | uuid | NOT NULL; PK агрегата |
| Stable public ID | text | NOT NULL, UNIQUE; формат Open |
| Controlled code | varchar(64) | NOT NULL; локальный registry FK или CHECK |
| Human text | text | NOT NULL только для обязательного содержания |
| Locale | varchar(35) | NOT NULL при локализуемой записи; BCP 47 validation |
| Timestamp | timestamptz | NOT NULL для recorded/created events |
| Date-only | date | NULL если неизвестна/неприменима |
| Boolean | boolean | NOT NULL с явной бинарной семантикой; NULL не используется как третий статус |
| Ordinal/counter | integer | NOT NULL, CHECK >= 0; UNIQUE внутри родителя |
| Exact quantity | numeric(p,s) | Precision/scale определяются доменным диапазоном; float не использовать |
| Structured value | jsonb | Schema-versioned; не использовать для обхода нормализации/ссылок |
| Digest | bytea или text | Algorithm и digest обязательны как пара |
| External binary | storage_ref text | Bytes за storage port |
| Actor reference | actor_kind varchar(24) + actor_id text | NOT NULL для аудируемого действия; user/service/system |
| Typed reference | target_kind varchar(64) + target_id text | NOT NULL для обязательной ссылки; allowlist + owner resolver; cross-module FK запрещён |
| Version | integer | NOT NULL, CHECK > 0; UNIQUE с aggregate ID |
| State | varchar(64) | NOT NULL; локальный dictionary FK или CHECK |

Общие created/recorded/valid-time поля добавляются только по семантической применимости. Immutable history не получает updated_at. Nullable допустим только при предметно обоснованной optionality.

## 3. Mapping всех 101 записей каталога

| ID | Физическое отображение-кандидат | Хранение | Обязательность / ключевой инвариант |
|---|---|---|---|
| K-01 | knowledge.knowledge_entity + entity_version | table + history | node_type K-01; stable public ID |
| K-02 | knowledge.knowledge_entity + content.publication_hierarchy_node | table + typed binding | canonical ID обязателен; hierarchy optional |
| K-03 | knowledge.knowledge_entity + entity_alias | table + child | node_type K-03; aliases 0..N |
| K-04 | knowledge.knowledge_entity + science.scientific_profile_slot + claim_profile OR hypothesis_profile | table + subtype | Claim XOR Hypothesis |
| K-05 | knowledge.knowledge_entity + graph.relation | table + relations | node_type K-05 |
| K-06 | knowledge.knowledge_entity + entity_alias + external_identifier | table + children | canonical identity; aliases 0..N |
| K-07 | knowledge.knowledge_entity + science.source_profile | table + profile | one canonical Source identity |
| K-08 | knowledge.knowledge_entity + scientific_profile_slot + argument_record OR evidence_record | table + subtype | Argument XOR Evidence |
| K-09 | knowledge.knowledge_entity + entity_alias + graph.relation | table + children | node_type K-09 |
| G-01 | graph.relation_type | table | group FK; code/version unique; endpoint validation |
| G-02 | graph.relation + relation_version | table + history | typed endpoints NOT NULL |
| G-03 | graph.relation_rationale | child table | relation_version FK and rationale NOT NULL |
| G-04 | graph.relation_provenance | child table | relation_version FK and provenance/time NOT NULL |
| G-05 | graph.relation_group | reference table | exactly eight approved codes |
| G-06 | graph.graph_projection | projection + storage port | version/filter hash/watermark; rebuildable |
| C-01 | content.content_item | table | public ID, kind, lifecycle, locale NOT NULL |
| C-02 | content.content_revision | table | content FK, locale, revision, author, time, checksum NOT NULL; freeze immutable |
| C-03 | content.content_body.payload | value object | one body/revision; representation Deferred ADR-005 |
| C-04 | content.content_element | child table | revision/type/ordinal NOT NULL; parent nullable only for root |
| C-05 | content.content_entity_binding | child table | content, entity ref, binding role NOT NULL |
| C-06 | content.publication_hierarchy_node | table | content, kind, sibling order NOT NULL; parent optional |
| C-07 | content.media_asset + content_asset_reference + storage port | table + storage | checksum/kind/rights/scan/lifecycle; bytes external |
| C-08 | content.localization_lineage | table | content/locale/source locale/state NOT NULL |
| C-09 | content.render_projection | projection + storage | revision/renderer/checksums; rebuildable |
| S-01 | science.claim_profile | table | K-04 ref, scope, version, state NOT NULL |
| S-02 | science.hypothesis_profile | table | K-04 ref, test conditions, predictions, version NOT NULL |
| S-03 | science.argument_record + argument_component | table + child | optional K-08 ref; complete needs Premise and Conclusion |
| S-04 | science.evidence_record + evidence_component | table + child | optional K-08 ref; one assessable unit |
| S-05 | science.evidence_assessment | table | evidence/method/scope/assessor/result/time NOT NULL |
| S-06 | science.source_profile | table | canonical K-07 ref NOT NULL; no second identity |
| S-07 | science.citation + source_locator | table + child | source and typed target NOT NULL |
| S-08 | science.source_locator | child/value | citation/kind/value NOT NULL |
| S-09 | science.epistemic_assessment | table | claim/method/assessor/result/rationale/time NOT NULL |
| S-10 | science.support_consensus_assessment | table | scope/method/result NOT NULL; sample conditional |
| S-11 | science.assessment_method | reference table | code/version/criteria/state NOT NULL |
| P-01 | knowledge.entity_version | child/history | entity/version/snapshot/checksum/actor/time NOT NULL |
| P-02 | knowledge.external_identifier | child | entity/namespace/provider/value/verification NOT NULL |
| P-03 | knowledge.entity_alias | child | entity/namespace/value/locale/state NOT NULL; active route unique |
| P-04 | knowledge.duplicate_candidate | table | two distinct entity refs; canonical pair order |
| P-05 | knowledge.merge_operation | table | source != target; decision/actor/time NOT NULL |
| P-06 | knowledge.retire_operation | table | entity/reason/actor/recorded/effective time NOT NULL |
| P-07 | owner-local provenance columns/children; graph.relation_provenance; ai.ai_provenance | value/child | provenance belongs to owning aggregate |
| P-08 | admin.audit_event | append-only table | actor/action/typed target/outcome/time NOT NULL |
| P-09 | owner-local lifecycle history/state transition | value/child | from/to/actor/reason/time for audited transitions |
| P-10 | owner-local tombstone/retention marker | deferred value | behavior blocked by privacy/legal gate |
| E-01 | editorial.submission + submission_target_snapshot | table + snapshot | target/snapshot/submitter/state/time NOT NULL |
| E-02 | editorial.editorial_assignment | child table | submission/reviewer/role/state/time NOT NULL |
| E-03 | editorial.review | table | assignment/snapshot/outcome/rationale/time NOT NULL |
| E-04 | editorial.coi_declaration | table | submission/actor/conflict state/time NOT NULL |
| E-05 | editorial.editorial_decision | table | submission/snapshot/decision/actor/rationale/time NOT NULL |
| E-06 | editorial.publication_event | append-only table | target/revision/event/visibility/actor/time NOT NULL |
| E-07 | editorial.appeal | table | decision/appellant/rationale/state/time NOT NULL |
| E-08 | editorial.publication_notice | table | event/kind/content/locale; published_at nullable until publication |
| E-09 | editorial.publication_schedule | table | submission/revision/action/planned_at/state NOT NULL |
| I-01 | iam.user_account | table | status/created_at NOT NULL; disabled_at optional |
| I-02 | iam.external_identity | child | user/issuer/subject/linked_at NOT NULL; UNIQUE issuer+subject |
| I-03 | iam.role | versioned configuration reference | stable code + version_no + label + configuration_state; immutable version row; not lifecycle aggregate |
| I-04 | iam.permission | versioned configuration reference | stable code + version_no + description + configuration_state; immutable version row; not lifecycle aggregate |
| I-05 | iam.access_grant | table | subject/target/target_version/scope/grantor/validity/grant_state; Role XOR Permission; exact target version |
| I-06 | Deferred pending organization/group domain approval | deferred | no table until scope approved |
| I-07 | iam.user_session | table | user/issued/expires/fingerprint NOT NULL; revoked_at optional |
| I-08 | iam.credential_reference | child | user/kind/secret_ref/state NOT NULL; secret bytes external; rotation uses two distinct aggregate transitions linked by operation/correlation IDs |
| I-09 | iam.access_grant.scope + policy_assignment.scope | value object | approved finite kinds global/module/resource; global ref NULL; module registered code; resource owner-resolved typed ref |
| I-10 | iam.access_policy + policy_assignment | tables | policy code/version/schema/payload/policy_state; assignment pins exact policy version and has independent assignment_state/validity |
| M-01 | ingest.import_job | table | operation ID/initiator/state/created_at NOT NULL; unique operation |
| M-02 | ingest.import_manifest | 1:1 child | job/schema version/fingerprint/payload NOT NULL |
| M-03 | ingest.quarantine_object + object storage | table + storage | job/checksum/media/scan/object ref NOT NULL |
| M-04 | ingest.staging_record | table | job/kind/key/payload/validation state NOT NULL; unique job+kind+key |
| M-05 | ingest.validation_result | table | job/phase/result/details/time NOT NULL |
| M-06 | ingest.data_quality_issue | table | job/severity/code/details/state NOT NULL |
| M-07 | ingest.import_preview | table | job/fingerprint/version/expiry/state NOT NULL |
| M-08 | ingest.import_approval | table | preview/approver/state/fingerprint NOT NULL; approved_at conditional |
| M-09 | ingest.reconciliation_result | table | job/record/target/outcome/details/time NOT NULL |
| M-10 | ingest.import_report — missing from initial inventory, add candidate table | model gap | report/metrics required by catalog; detailed schema Open |
| F-01 | search.search_document | projection | source/version/visibility/locale/indexed_at NOT NULL |
| F-02 | search.index_version | reference | schema/config version and compatibility NOT NULL |
| F-03 | search.indexing_job | table | operation/source/action/state/time NOT NULL |
| F-04 | search.ranking_configuration | versioned reference | code/version/payload/state NOT NULL |
| F-05 | search.search_sync_state | operational projection | checkpoint/status/lag/error state |
| L-01 | learning.learning_path | table | goal/audience/state NOT NULL |
| L-02 | learning.learning_step | child | path/ordinal/type/target ref NOT NULL |
| L-03 | learning.sequence_rule | child/value | path/rule/payload NOT NULL; cycle validation |
| L-04 | learning.learner_progress | table | actor/path/step/state/time NOT NULL; privacy gate |
| L-05 | learning.learning_activity_result | table | actor/path/step/action/result/time NOT NULL |
| L-06 | learning.curated_binding | child | path/target/role/order NOT NULL |
| A-01 | ai.ai_job | table | initiator/purpose/scope/scenario/status/time NOT NULL |
| A-02 | ai.ai_scenario + versioned policy | reference | code/version/allowlist/state NOT NULL |
| A-03 | ai.provider_model_reference | configuration reference | provider/model adapter ref; secrets external |
| A-04 | ai.tool_invocation | child | job/tool/version/outcome/time NOT NULL |
| A-05 | ai.ai_suggestion | table | job/context/source/payload/state/time NOT NULL |
| A-06 | ai.ai_validation | table | suggestion/validator/outcome/reasons/time NOT NULL |
| A-07 | ai.human_decision | table | suggestion/actor/decision/time NOT NULL |
| A-08 | ai.ai_provenance | child/value | model/version/template/context/policy/trace NOT NULL |
| U-01 | public_view.public_read_model | projection | source/version/publication snapshot/visibility/time NOT NULL |
| U-02 | public_view.navigation_item | projection | route/label/order/parent ref NOT NULL |
| U-03 | public_view.sitemap_entry | projection | canonical route/lastmod/visibility NOT NULL |
| U-04 | public_view.page_composition | projection | route/composition version/source refs NOT NULL |
| O-01 | admin.admin_setting | table | key/type/scope/value schema/version/audit NOT NULL |
| O-02 | owner-local reference governance metadata + admin delegated workflow | value + workflow | owning module retains dictionary values |
| O-04 | admin.audit_access_request | table | requester/scope/purpose/state/decision/time NOT NULL |
| O-05 | ops.health_observation + telemetry/backup adapters | operational record/projection | timestamp/component/check/result NOT NULL |

**Coverage:** 101/101 IDs mapped. I-06 is explicitly deferred. M-10 is a model gap requiring addition to physical inventory. O-02 is owner-local governance metadata, not a centralized domain dictionary.

### 3.1 IAM versioned configuration catalogs — I-03/I-04

`iam.role` and `iam.permission` are versioned reference/configuration catalogs, not lifecycle aggregates. A stable `code` identifies the logical role or permission; each version is a distinct immutable row identified by its own stable row ID and `(code, version_no)`. Candidate configuration states are `Draft`, `Active`, `Deprecated`, and `Retired`; these describe a catalog version's usability, not an entity lifecycle. Only one version per code may be Active at a time. Activation is an audited owner command; activated versions and their role composition are immutable. A new version is created to change label/description or role composition. Deprecated/Retired versions cannot be newly granted or newly activated in assignments, but remain resolvable for historical grants and audit. The exact semantics of whether already-active grants continue using a deprecated version are explicitly pinned by the grant's `target_version_no`; revocation remains a separate grant command.

`role_permission` is version-specific: a role version contains an immutable set of permission-version references. It must not silently float to the latest permission version. Changing composition creates a new role version. This section does not add role/permission to the lifecycle aggregate allowlist in PDM §21.1.

## 4. Детальные контракты критических структур

### 4.1 knowledge.knowledge_entity

| Column | Candidate type | Null | Constraint |
|---|---|---:|---|
| id | uuid | NO | PK |
| public_id | text | NO | UNIQUE |
| node_type_code | varchar(16) | NO | CHECK K-01..K-09 |
| lifecycle_state | varchar(32) | NO | CHECK Active/Protected/Retired/Merged; exact allowlist is owner-controlled |
| created_at | timestamptz | NO | immutable creation time |
| created_by_kind | varchar(24) | NO | actor allowlist |
| created_by_id | text | NO | actor reference |
| retired_at | timestamptz | YES | non-NULL iff lifecycle_state = Retired; NULL for Active, Protected and Merged |

**Lifecycle field contract (LSM-XW-004):** lifecycle_state has the exact allowlist Active/Protected/Retired/Merged. Protected is a canonical-entity protection state, not a public-visibility grant; commands fail closed while an effective protection/hold applies. Retiring is deliberately absent: an in-flight retirement is represented by retire_operation and its owner-local operation state. While that operation is Applying or NeedsReconciliation, Knowledge Core rejects conflicting mutations/bindings based on the operation record; the entity state remains Active until the atomic completion transaction changes it to Retired. The transition ledger carries actor, reason, decision and context snapshot where required; no speculative protection columns are added.

retired_at is set in the same local transaction as Active→Retired and retire_operation completion. It is NULL in every other lifecycle state. Merged is represented by an active entity_resolution record and is not an alias or retirement timestamp. No direct restore/unmerge is allowed; repair is a new compensating operation. Retired/Merged IDs remain historically addressable subject to authorization and privacy policy, but cannot be used as fresh canonical targets.

### 4.2 Scientific subtype registry

| Structure | Column | Candidate type | Null | Constraint |
|---|---|---|---:|---|
| scientific_profile_slot | knowledge_entity_ref | text | NO | PK; K-04/K-08 type checked through Knowledge Core |
| scientific_profile_slot | profile_kind | varchar(16) | NO | CHECK Claim/Hypothesis/Argument/Evidence |
| scientific_profile_slot | profile_id | uuid | NO | UNIQUE(profile_kind,profile_id); local resolver |
| claim_profile | id, knowledge_entity_ref | uuid, text | NO | PK; unique K-04 ref |
| hypothesis_profile | id, knowledge_entity_ref | uuid, text | NO | PK; unique K-04 ref |
| argument_record | id | uuid | NO | PK |
| argument_record | knowledge_entity_ref | text | YES | unique when present; K-08 ref |
| evidence_record | id | uuid | NO | PK |
| evidence_record | knowledge_entity_ref | text | YES | unique when present; K-08 ref |

Invariant: one slot per canonical node; slot kind and profile row agree; K-04 Claim XOR Hypothesis; K-08 Argument XOR Evidence. A deferred cross-table constraint trigger is a candidate; exact DB implementation remains pending DDL review. Service-only validation is insufficient as sole integrity barrier under concurrent writes.

### 4.3 content.content_element

| Column | Candidate type | Null | Constraint |
|---|---|---:|---|
| id | uuid | NO | PK |
| revision_id | uuid | NO | FK content_revision; UNIQUE(id,revision_id) candidate key |
| parent_element_id | uuid | YES | composite self-FK (parent_element_id,revision_id) to (id,revision_id) |
| ordinal | integer | NO | CHECK >= 0 |
| element_type | varchar(64) | NO | controlled vocabulary |
| payload | jsonb candidate | NO | schema-versioned; ADR-005 may change representation |

Root and non-root sibling uniqueness both require enforcement. Candidate options: separate partial unique indexes for parent IS NULL and parent IS NOT NULL, or normalized parent-scope key. Cycle prevention is an aggregate invariant; FK alone does not prevent cycles.

### 4.4 Evidence component ownership

Evidence assessment component scope must use composite FK (component_id,evidence_id) to evidence_component(id,evidence_id). Whole-evidence scope requires component_id NULL; component scope requires non-NULL component_id. CHECK couples scope kind and nullability.

### 4.5 Identity & Access grant and policy contracts — I-05/I-09/I-10

These field contracts materialize owner-approved IAM-02 decisions. Candidate SQL types are illustrative; no DDL is authorized.

**iam.access_grant**

| Field | Candidate type | Null | Contract |
|---|---|---:|---|
| id | uuid | NO | PK; stable grant identity |
| subject_kind / subject_ref | varchar / uuid | NO | Field-specific principal allowlist and IAM resolver; user_account supported; service_principal remains subject to TR-OPEN-004 |
| target_kind / target_ref | varchar / uuid | NO | Exactly one target: role XOR permission; finite target-kind check |
| target_version_no | integer | NO | Exact role/permission version; no implicit latest resolution |
| scope_kind / scope_ref | varchar / typed ref | conditional | global => NULL; module => registered module code; resource => stable typed reference validated by owning resolver |
| grantor_actor_kind / grantor_actor_ref | varchar / text | NO | Actor who issued the grant; cannot be self-grant |
| valid_from | timestamptz | NO | Inclusive lower bound, evaluated using authoritative server UTC time |
| valid_until | timestamptz | YES | Exclusive upper bound; NULL means no scheduled end; if present must be greater than valid_from |
| grant_state | varchar(24) | NO | Pending, Active, Suspended, Revoked, Expired; only Active within validity interval can contribute a grant |
| revoked_at | timestamptz | YES | Required for Revoked; immutable revocation timestamp |
| created_at / operation_id | timestamptz / uuid | NO / NO | Creation provenance and idempotent command identity |

**iam.access_policy**

| Field | Candidate type | Null | Contract |
|---|---|---:|---|
| id | uuid | NO | PK; stable version identity |
| policy_code | varchar(128) | NO | Stable logical policy identity |
| version_no | integer | NO | Positive version; UNIQUE(policy_code, version_no) |
| rules_schema_version | varchar(64) | NO | Versioned schema for declarative policy payload |
| rules_payload | jsonb | NO | Schema-validated declarative rules; arbitrary executable code prohibited |
| policy_state | varchar(24) | NO | Draft, Active, Superseded, Retired; version configuration state |
| created_at / created_by | timestamptz / actor ref | NO | Immutable creation provenance |
| activated_at / activated_by | timestamptz / actor ref | conditional | Required on activation; activation audited |

An activated policy version is immutable. A changed policy is a new version. Superseded prevents new assignments but existing active assignments pinned to that exact version continue to apply; Retired immediately disables the policy for all requests, including existing assignments, and authorization fails closed until explicit replacement or revocation. No automatic reassignment.

**iam.policy_assignment**

| Field | Candidate type | Null | Contract |
|---|---|---:|---|
| id | uuid | NO | PK; stable assignment identity |
| policy_id / policy_version_no | uuid / integer | NO | Exact policy version pin; no floating latest |
| scope_kind / scope_ref | varchar / typed ref | conditional | Same approved global/module/resource rules as access_grant |
| priority | integer | NO | Stable ordering/explanation only; cannot override deny |
| valid_from / valid_until | timestamptz | NO / YES | Inclusive lower bound; exclusive upper bound; NULL upper bound means no scheduled end |
| assignment_state | varchar(24) | NO | Pending, Active, Suspended, Revoked, Expired; Pending never applies |
| assigned_by / created_at | actor ref / timestamptz | NO | Assignment provenance |
| revoked_at / operation_id | timestamptz / uuid | conditional / NO | Revocation provenance and idempotent command identity |

Policy assignment applies policy constraints to matching requests; it never grants a role or permission. At authorization time, IAM evaluates current grants, exact pinned versions, scope/time matching, applicable policy assignments and resource/assignment constraints. Any unresolved reference, invalid policy schema/evaluator error, missing positive grant or failed mandatory condition denies. Explicit deny overrides allow. Cached effective permissions are advisory only and cannot preserve access after revocation, expiry or account/session disablement.

Expiry is a security-time check at every protected request: valid_from inclusive; valid_until exclusive; NULL valid_until means no scheduled end. A scheduler may append an Expired transition for history but is not the security enforcement boundary.

Domain workflow approvals do not create IAM grants or policy assignments implicitly. The domain owner may request an explicit IAM command through a documented contract; the IAM module alone owns and commits the grant/assignment.
## 5. Typed target registries

| Reference family | Owner | Allowlisted target kinds (candidate) | Validation |
|---|---|---|---|
| Citation target | Scientific Apparatus | content revision, argument, evidence, claim profile, knowledge entity | owner resolver + immutable target/version snapshot |
| Submission target | Editorial Workflow | content item/revision, knowledge entity, graph relation/version, scientific record | owner snapshot contract |
| Learning target | Learning | content item/revision, knowledge entity, graph relation, learning action | owner resolver + eligibility/visibility |
| Grant target | Identity & Access | role XOR permission | local FK/constraint |
| Grant subject/scope | Identity & Access | user/service principal; approved scope kinds | fail-closed resolver; organization scope deferred |
| Audit target | Administration & Audit | registered aggregate kind + stable ID | opaque typed ref; event survives target retirement |
| AI context/provenance | AI Assistance | approved source/content/entity/model/scenario refs | allowlist + permission inheritance + transfer policy |
| Graph endpoints | Graph & Relations | K-01..K-09 | Knowledge Core validates type/lifecycle |

Unknown target kinds fail closed. Registry definitions are owned/versioned by the referencing module; they do not permit cross-module table access. Resolver failures are surfaced for reconciliation, never silently repaired.

## 6. Delete, update and version policy

| Relationship | Delete | Update | Constraint behavior |
|---|---|---|---|
| Aggregate → owned child | RESTRICT by default; explicit aggregate command | mutable only before freeze | local FK; deferred only for proven cyclic invariant |
| User → identity/session/credential | disable/revoke, not cascade hard-delete | unlink/revoke audited | erasure blocked by privacy/legal gate |
| Entity → entity_version | RESTRICT; preserve history | append new version | immutable child |
| Entity → alias/external ID | deactivate/retire | append state/version; no silent retarget | local FK |
| Entity merge | never delete source; preserve redirect | explicit merge operation | orchestration + reconciliation |
| Content → revisions/body/elements | logical lifecycle; no destructive cascade | frozen revision immutable | composite ownership |
| Revision → render projection | projection may be removed/rebuilt | new projection version | derived data |
| Relation → versions/rationale/provenance | preserve history; retire relation | append relation version | local FK |
| Submission → reviews/decisions/snapshots | preserve history | append review/decision cycle | local FK |
| Import → quarantine/staging/results | policy-controlled lifecycle; no duration assigned | append validation/reconciliation | local FK; retention gate |
| AI job → invocation/suggestion/decision | preserve decision/provenance | append result/decision | privacy/AI gate |
| Search/graph/public projections | delete/rebuild allowed | regenerate | no cascade into canonical source |
| Audit event | no application update/delete | append correction event | append-only; retention gate |

No blanket ON DELETE CASCADE is approved. ON UPDATE CASCADE is not used for stable IDs. Retention, erasure, legal hold, backup expiry and tombstone behavior remain blocked by LDM-OPEN-011. This is a policy baseline, not executable FK DDL.

## 7. Version and temporal semantics

- Aggregate identity is stable; version sequence is monotonic per aggregate (and locale for content revisions).
- Frozen content revisions, entity snapshots, relation versions, submission snapshots, audit events and human AI decisions are immutable.
- Mutable operational state is a current-state projection; audited state transitions are recorded separately.
- recorded_at is system-recorded UTC; valid_from/to are added only where domain semantics require valid time.
- Cross-module refs use stable identity; snapshot/version token is additionally stored for historical reproducibility.
- Merge, retire, correction, retraction and unpublish are explicit operations, not physical deletes.
- Search/graph/public projections are versioned and rebuildable.

## 8. Open issues

- ADR-009 Open: final database engine/version/driver.
- ADR-005 Open: content representation comparison and round-trip evidence.
- LDM-OPEN-011 Deferred gate: retention, erasure, anonymization, legal hold and backup expiry.
- UUID generation/public ID format, temporal coverage, tenant model, outbox/inbox, object storage, detailed permissions and FTS languages remain open.
- I-06 membership deferred until organization/group domain is approved.
- M-10 import report must be added to physical inventory or explicitly folded into reconciliation report contract; do not silently omit.

## 9. Evidence limitations

Static reconciliation only. No DB engine, DDL, migrations, query plans, concurrency/security/performance tests or ER renderer were run. Type mappings and relational constraints require review and later database-level verification after owner acceptance.

## 10. Change log

- 0.1.0 — initial type conventions, 101-entry mapping, critical field contracts, typed-reference registry, delete/update/version policy and open gates.


## 11. Corrective design cross-reference

`PHYSICAL_CORRECTIVE_DESIGN.md` 0.2.0 records CD-OPEN-001..010 Accepted by owner. PDM 0.7.0 and this dictionary now materialize 12 owner-local transition ledgers plus 2 Knowledge Core merge structures. The common envelope is not a catalog entity or shared table. Exact source-to-registry reconciliation passes at 104/104 IDs and field lists; aggregate-specific transition and provenance semantics remain subject to further review.

Version axes remain distinct: aggregate version, domain revision/profile/relation version, snapshot token/checksum, event schema version, content format/schema version, AI execution/context versions and deployment schema version. This section is a design pointer, not a claim that all physical fields are already present.

## 12. Owner-approved corrective structures and field dictionary

Owner approval: CD-OPEN-001..010 Accepted 2026-12-17. This section maps the approved principles into 14 candidate physical structures added by PHYSICAL_DATA_MODEL.md 0.7.0. These are cross-cutting implementation structures and do not add catalog entity IDs; the 101/101 domain catalog mapping remains unchanged. No DDL is authorized.

### 12.1 Common owner-local transition ledger field contract

Each of the twelve module-owned `<schema>.state_transition` tables has the following candidate field dictionary. The aggregate_kind allowlist is finite and module-specific as recorded in PDM §21.1; no cross-schema/global ledger exists.

| Field | Type candidate | Null | Meaning / constraint |
|---|---|---:|---|
| transition_id | UUID | NO | PK; immutable transition identity |
| aggregate_kind | varchar(64) | NO | Finite owner-module allowlist; no arbitrary table names |
| aggregate_ref | stable ID / UUID candidate | NO | Opaque ID resolved only by owning module command |
| from_state | varchar(64) | YES | NULL only for initial creation; aggregate-specific state vocabulary |
| to_state | varchar(64) | NO | State after transition |
| transition_code | varchar(96) | NO | Registered owner-module transition command code |
| operation_id | UUID / stable opaque ID | NO | Idempotency identity of the command |
| correlation_id | UUID / stable opaque ID | conditional | Required for multi-step workflow; may equal operation_id for single operation |
| causation_id | UUID / stable opaque ID | conditional | Direct command/event cause when causally derived |
| actor_kind | varchar(32) | NO | Registered user/service/system actor kind |
| actor_ref | stable opaque ID | NO | Stable actor identity; system process must use registered system actor |
| occurred_at | timestamptz candidate | NO | Domain occurrence time, UTC |
| recorded_at | timestamptz candidate | NO | Owner persistence time, UTC; immutable |
| reason_code | varchar(96) | conditional | Required for privileged/terminal/merge/retire/revoke/retract/exception transitions |
| reason_text | text | conditional | Explanation where policy requires; minimize sensitive data |
| decision_ref | typed stable ref | conditional | Formal decision/approval reference |
| aggregate_version_after | bigint candidate | NO | Monotonic aggregate version after commit |
| context_schema_version | integer | conditional | Schema version for optional immutable context payload |
| context_snapshot_ref | typed stable ref | conditional | Exact snapshot when reproducibility requires it |
| context_checksum | varchar(128) | conditional | Integrity checksum for referenced snapshot |

Candidate keys: PK(transition_id); UNIQUE(aggregate_kind,aggregate_ref,aggregate_version_after). Append-only; no updated_at. A module-local resolver validates aggregate_ref against the finite aggregate_kind and the owning module. No cross-module FK. Current state, transition, aggregate version and producer-local outbox event commit atomically. Event schema_version is not aggregate_version.

### 12.2 Knowledge Core merge support structures

**knowledge.entity_resolution**

| Field | Type candidate | Null | Meaning / constraint |
|---|---|---:|---|
| resolution_id | UUID | NO | PK |
| source_entity_id | UUID | NO | Local FK to knowledge_entity; source != target |
| target_entity_id | UUID | NO | Local FK to knowledge_entity; same node type by default |
| merge_operation_id | UUID | NO | Local FK to merge_operation |
| resolution_version | bigint | NO | Monotonic per source entity |
| resolution_state | varchar(24) | NO | Candidate values Active/Superseded; no generic alias state |
| activated_at | timestamptz | NO | Domain activation time |
| recorded_at | timestamptz | NO | Immutable persistence time |
| actor_kind / actor_ref | typed actor | NO | Initiating actor or registered system actor |

Constraints: UNIQUE(source_entity_id,resolution_version); at most one active resolution per source; append-only history. LSM-XW-004: a resolution may be activated only in the same Knowledge Core transaction as source Active→Merged; source and target are distinct, same node type by default, and target must be canonical Active (not Protected, Retired or itself redirected). Resolver rejects cycles and non-canonical targets; it returns requested ID, resolved canonical ID, source lifecycle state, resolution status and version. This table is distinct from entity_alias, external_identifier and public_route_alias.

**knowledge.merge_consumer_status**

| Field | Type candidate | Null | Meaning / constraint |
|---|---|---:|---|
| merge_operation_id | UUID | NO | Local FK to merge_operation |
| consumer_module | varchar(48) | NO | Registered module code |
| reference_family | varchar(96) | NO | Registered typed-reference family/contract key |
| registry_version | integer | NO | Immutable version of impact/typed-reference registry used |
| status | varchar(32) | NO | Pending/Processing/Terminal/Blocked/Failed candidate orchestration status |
| disposition | varchar(32) | conditional | Preserved/RetargetedInNewVersion/ReviewRequired/Invalidated/NotApplicableApproved |
| acknowledgement_operation_id | stable ID | conditional | Consumer acknowledgement operation; idempotent |
| resulting_aggregate_ref | stable ID | conditional | Consumer-owned aggregate identity, stored as opaque receipt only |
| resulting_aggregate_version | bigint | conditional | Consumer-reported version after reconciliation |
| last_error_code | varchar(96) | conditional | Sanitized error code, no unrestricted payload |
| updated_at | timestamptz | NO | Current orchestration status update time |

Unique key: (merge_operation_id, consumer_module, reference_family). This is Knowledge Core orchestration metadata only; it is not a consumer-domain write. Every status transition is recorded in knowledge.state_transition. Merge Completed requires terminal dispositions for all mandatory families or explicit owner-approved exception.

### 12.3 Extended Knowledge Core merge_operation contract

Existing `knowledge.merge_operation` is retained and extended; it is not a second table. Required candidate fields: operation_id (unique idempotency key), correlation_id, causation_id, source_entity_id/target_entity_id, source_version_before/after, target_version_before/after, source_node_type/target_node_type, decision_ref, decision_snapshot_ref/checksum, reason_code, actor_kind/ref, state_code, impact_manifest_ref/checksum, registry_version, canonical_resolution_version, created_at, committed_at, completed_at. Source and target types must match unless a separately approved compatibility rule exists. Direct unmerge is prohibited; repair is a new compensating operation.

### 12.4 Owner operation/provenance/version field overlays

| Owner records | Required/common fields | Conditional provenance/snapshot fields | Version rule |
|---|---|---|---|
| knowledge.entity_version | operation_id, actor_kind/ref, occurred_at, recorded_at, aggregate_version | correlation_id, causation_id, reason/decision, checksum | Immutable entity version; merge pins before/after source and target versions |
| content.content_revision | operation_id, author_actor, recorded_at, revision_no, freeze_state, checksum | correlation_id, causation_id, format_code/version, asset and binding version tokens | Immutable per content+locale revision once frozen; ADR-005 format remains Open |
| science claim/hypothesis/argument/evidence/profile/association | operation_id, actor, recorded_at, aggregate version | source/method refs+versions, rationale, provenance checksum | Monotonic owner versions; assessments/citations pin exact method/source/target snapshots |
| editorial submission_target_snapshot/review/decision/publication | operation_id, actor, captured/recorded time, immutable snapshot token/checksum | all semantically relevant source aggregate versions and policy version | Review/decision/publication pinned to exact snapshot; corrections create new event/snapshot |
| ai.ai_job/ai_suggestion/ai_provenance | operation_id, requester/actor, scenario/policy version, model/provider version | prompt/template/tool versions, retrieval manifest, source versions/checksums, ACL watermark, locale/parameters | Immutable minimized context manifest; stale context/permission/resolution requires revalidation |

The operation envelope is a logical contract and is not materialized as a global table. Fields are stored only where their semantics apply. Domain history remains owner-local; admin.audit_event remains central append-only audit. No universal provenance table, global state history, universal bitemporal model or retention policy is introduced.

### 12.5 Coverage and limitations

The 14 structures are additional cross-cutting physical structures beyond the 101 catalog mappings. PDM 0.7.0 adds them to the candidate inventory. ER registry and lifecycle/provenance matrix must be reconciled to 104 candidate tables. This is documentary design only: no DB catalog, DDL, migration, concurrency, permission, renderer or runtime validation has been performed.


### 12.6 Lifecycle state-machine field semantics — 2026-12-18

Aggregate-specific state values and transition codes are defined in [PHYSICAL_LIFECYCLE_STATE_MACHINES.md](PHYSICAL_LIFECYCLE_STATE_MACHINES.md) 0.1.0, not as one global state enum. Each module-local state_transition row must resolve aggregate_kind/ref through the owner resolver and validate from_state, to_state and transition_code against that aggregate's registered contract.

The dictionary's common ledger fields remain unchanged. Candidate state vocabularies, permission keys and transition codes are Draft; no finite executable CHECK values or DDL are asserted until owner review, ADR-010 and contract reconciliation are complete. Immutable facts remain append-only and do not receive artificial lifecycle states.


### 4.6 IAM-03 credential-reference field contract — owner-accepted design

`iam.credential_reference` stores only an opaque reference to secret material held by an external secret manager. It must not store passwords, API keys, tokens, private keys, recovery codes, one-time codes or secret-bearing provider responses. The current field inventory (`id`, `user_id`, `credential_kind`, `secret_ref`, `status_code`) is sufficient for the accepted IAM-03 design baseline: stable credential identity plus operation/correlation identifiers in owner-local transition history. Provider identity, sequence, supersession link and retry metadata are not approved as additional fields; no new field is added without a separate field-level requirement. A compromised credential must not return to Active. Rotation is not one cross-aggregate state transition: old credential `Compromised → Revoked` and new credential `∅ → PendingVerification` are separate owner-local transitions. IAM-03-OPEN-01..05 are accepted; LSM-XW-003 is addressed at design level, subject to full contract reconciliation.


### 4.7 IAM-03 accepted field and lifecycle semantics — 2026-12-18

- Existing `credential_reference` fields remain unchanged: `id`, `user_id`, `credential_kind`, `secret_ref`, `status_code`. The accepted owner decision does not authorize speculative columns for provider, sequence, supersession or retry counters.
- Multiple Active credentials of the same `credential_kind` are valid. Commands address the exact `credential_reference.id`; sibling credentials are unaffected by rotation.
- `secret_ref` is opaque and points to external secret storage. No secret bytes, tokens, private keys, recovery/one-time codes or secret-bearing provider responses may be persisted in any IAM field, transition snapshot, audit, log or event payload.
- Rotation creates separate old/new aggregate transitions in `iam.state_transition`, in one local IAM transaction after external provisioning; the two facts share operation/correlation identity. No global rotation table, distributed transaction or new event is implied.
- Confirmed compromise revokes all active `iam.user_session` records for the affected user; this is an owner-local IAM operation and does not require a session-to-credential relationship.
- Pending verification is not eligible for authentication. Transient verification errors do not transition the credential; definitive failure/expiry closes it as Revoked with reason code. Retry uses a new credential aggregate.
- Provider-specific credential-kind allowlist, proof protocol, challenge TTL/retry limits and secret-manager recovery contract remain undefined until their respective decisions/contracts are completed.


### 4.8 LSM-XW-005 accepted field semantics — 2026-12-18

| Aggregate | Existing candidate fields | State/uniqueness and field contract |
|---|---|---|
| knowledge.entity_alias | id, entity_id, namespace, normalized_value, locale, alias_state | State allowlist PendingReview/Active/Rejected/Retired. Active unique key: namespace + normalized_value + locale. Normalization algorithm/version is namespace-specific and must be reproducible. Collision fails closed. Alias target must be eligible canonical entity. |
| knowledge.external_identifier | id, entity_id, namespace, provider, identifier_value, verification_state | State allowlist PendingVerification/Active/Rejected/Revoked. Identity key namespace + provider + normalized value. Enforce uniqueness across PendingVerification and Active only where provider guarantees uniqueness and define provider uniqueness scope explicitly. Otherwise permit multiplicity but reject ambiguous resolution. Verification evidence is required to activate. |
| knowledge.duplicate_candidate | id, entity_a_id, entity_b_id, status, confidence, evidence_ref, detected_at | State allowlist Open/UnderReview/Confirmed/Dismissed/Superseded. Distinct endpoints, canonical pair ordering, at most one non-terminal active pair. Pin compared versions and evidence snapshot/checksum. Confirmed is not merge authorization. |

Rejected/Retired aliases, Rejected/Revoked external identifiers and Confirmed/Dismissed/Superseded duplicate candidates are terminal. Retry/reassessment creates a new aggregate; historical decisions are immutable. A successor candidate may identify supersedes_candidate_id as a logical relationship; its physical column remains subject to explicit field-level inventory reconciliation before materialization. Alias normalization algorithm/version, provider uniqueness scope, and evidence snapshot representation are required contract metadata but must not be invented as physical columns without field-level review. No additional table is approved.



### 4.9 LSM-XW-006 operation and receipt field semantics — 2026-12-18

| Aggregate / contract | Existing candidate fields / owner | Required semantics |
|---|---|---|
| knowledge.merge_operation | Existing Knowledge Core operation record; operation_id, correlation/causation context, source/target identity and pinned versions, decision/snapshot/checksum, actor/reason, state, impact manifest/registry version and timestamps as already specified in §12.3 | State allowlist Proposed/Approved/Applying/NeedsReconciliation/Completed/Rejected/Cancelled/Failed; Failed terminal; same operation_id + same payload idempotent; same ID + different payload rejected. |
| knowledge.retire_operation | Existing Knowledge Core operation record; entity/reason/actor/recorded/effective time plus operation/provenance overlays already defined in PDM | Same operation-state vocabulary and idempotency rules. Applying/NeedsReconciliation locks the still-Active entity. Completed atomically sets Retired + retired_at. Failed terminal; after Failed use a new compensating operation. |
| knowledge.merge_consumer_status | Existing Knowledge Core orchestration projection keyed by merge_operation_id + consumer_module + reference_family | Merge-only orchestration summary; status reflects Pending/Processing/Terminal/Blocked/Failed, but Blocked/Failed are nonterminal for operation completion. Disposition allowlist: Preserved/RetargetedInNewVersion/ReviewRequired/Invalidated/NotApplicableApproved. It does not constitute the consumer's durable receipt. |
| Owner-local consumer receipt (logical contract) | Existing consumer-owned reconciliation/inbox/aggregate-history mechanisms; no dedicated receipt table | Durable, idempotent receipt linked to operation_id and consumer/reference family, pinned registry version, explicit disposition, acknowledgement identity, resulting local aggregate version where applicable, recorded time and safe failure code. Consumer owns and exposes receipt; Knowledge Core never writes consumer data. |

No new retire-receipt table, shared receipt table, global history table, or physical column is approved by LSM-XW-006. Exact mapping of receipt metadata to existing owner-local records and any required field additions must pass field-level reconciliation before materialization. A receipt missing, stale, blocked, failed or ambiguous is nonterminal. ReviewRequired is terminal for the technical disposition only if its follow-up obligation is independently tracked and auditable. NotApplicableApproved requires explicit authorized policy evidence.



### 4.10 LSM-XW-007 — media asset dimension dictionary (2026-12-18)

| Logical field / result | Ownership | Allowed values / semantics | Physical mapping status |
|---|---|---|---|
| scan_status | Content Management; scanner assessment for exact byte identity | Pending, Scanning, Passed, Failed, Error, Stale. Bound to checksum algorithm/value and scanner/policy version; result immutable. | Replaces ambiguous candidate `scan_state`; exact assessment/version fields require field-level reconciliation. |
| rights_status | Content Management rights decision | Unknown, PendingReview, Granted, Restricted, Denied, Revoked, Expired. Decision is versioned/evidenced and scope-evaluated; terminal outcomes reconsidered by a new decision version. | Replaces ambiguous candidate `rights_state`; evidence/decision storage shape not approved. |
| availability_state | Derived policy evaluation, per use_context | Available, Restricted, Pending, Unavailable. Never independently authored; recomputed from scan, rights, lifecycle, storage and blocking holds for the exact context. | Derived result, not a global persisted media_asset column. Evaluation inputs/context fingerprint and policy version must be traceable. |
| lifecycle_state | Content Management media_asset aggregate | Active, Retired. Describes asset lifecycle only; Retired terminal; re-ingest uses a new identity. | Existing candidate field retained with narrowed allowlist. |
| content_asset_reference.state | Content Management revision binding | Pending, Active, Invalidated, Removed. Activation checks actual usage_role/context; serving re-evaluates contextual availability. | Existing candidate lifecycle retained; no implicit state cascade on asset rights/scan change. |

Fail-closed precedence: hard deny/hold → Unavailable; otherwise incomplete/indeterminate required input → Pending; otherwise permitted only with enforceable restrictions → Restricted; otherwise → Available. Hard deny wins over Pending. Missing scanner, missing rights evidence, missing/corrupt storage or unknown policy is never treated as approval.

Rights evaluation context is a typed input resolved through an approved finite policy/context registry. Purpose is mandatory; audience, territory, channel, transformation and time window apply where specified by the rights instrument. These are evaluation dimensions, not approved new columns. Exact field additions and storage mapping are deferred to field-level reconciliation; no new table or DDL is approved.

### 4.11 P-01 field semantics — LSM-XW-008..010 (2026-12-18)

This section supersedes conflicting earlier candidate semantics for these aggregates; historical rows are not an alternate active contract.

| Aggregate | Approved semantics | Physical disposition |
|---|---|---|
| content_item | Draft/Active/Retired; Retired blocks new work; Editorial owns existing publication withdrawal | Existing field retained |
| content_revision | Draft/Validated/Frozen/Superseded/Withdrawn; Frozen immutable/no thaw | Existing field retained; naming reconciliation open |
| Freeze snapshot | Exact revision ID/version/checksum/locale/reference manifest | Logical token; no field/table approved |
| Working lineage | One active line per content+locale; stale edits fail | No branch fields approved |
| argument_record | Draft/Complete/Superseded/Withdrawn; Complete is Premise+Conclusion structure only | Existing field, narrowed semantics |
| evidence_record | Draft/Validated/Superseded/Withdrawn; validation is structural/provenance only | Field mapping open |
| evidence_assessment | Immutable/versioned, method-pinned, Evidence-scoped | Scope/version mapping open |
| evidence_claim_association | Proposed/Active/Challenged/Superseded/Withdrawn; pins endpoint versions | Existing aggregate; snapshot mapping open |
| source_profile | Draft/Verified/Superseded/Withdrawn; Verified is identity/provenance only | No trust score |
| relation_group | Fixed eight-group baseline | Existing registry; no new store |
| relation_type/relation_version | Immutable semantic version; exact type/group pin | Exact version linkage mapping open |

Do not silently add branch IDs, trust scores, scope columns, endpoint snapshot columns or taxonomy-version columns. Reconcile current inventory first. No DDL/migrations.



### 4.12 P-02 Editorial Workflow field semantics — LSM-XW-011..013 (2026-12-18)

This owner-approved section defines logical field semantics only. It does not silently add physical columns or alter the candidate table inventory.

| Existing aggregate | Approved field/record semantics | Physical disposition |
|---|---|---|
| editorial.submission | Canonical state codes from PDM §26.1; display labels are presentation-only. Same submission identity across return/resubmission; distinct review cycle and exact frozen snapshot per resubmission. | Existing aggregate retained; cycle identity/snapshot linkage must be reconciled against existing fields before any addition. |
| editorial.editorial_assignment | Proposed/Active/Completed/Revoked/ConflictBlocked; reassignment is a new assignment identity; no reopening terminal assignments. | Existing aggregate retained; no new fields approved. |
| editorial.appeal | Existing state machine plus exactly one immutable outcome Uphold/ReopenReview/Remand when Decided; pins original decision version and grounds/evidence snapshot. | Outcome is required logical decision attribute; exact representation within existing appeal/decision records remains field-level reconciliation. No new table/column approved. |
| editorial.publication_schedule | One aggregate identity per execution attempt; Failed retry creates a new attempt identity; attempt lineage is logical operation/correlation context. | Existing aggregate retained; no attempt registry/table or new column approved. |
| editorial.publication_event | Append-only publish/unpublish/emergency-unpublish/republish/correction/retraction facts, each bound to exact revision/snapshot and visibility decision. | Existing append-only event retained; no new event store. |
| editorial.publication_notice | Historical notice remains associated with its publication event; corrections/retractions do not overwrite prior notices. | Existing aggregate retained. |
| Emergency review obligation | Mandatory follow-up editorial review after emergency unpublish; reason, actor, time, outcome and audit evidence required. | Logical obligation only; map to existing owner-local workflow/audit mechanisms before any field addition. |

Canonical state and transition details are authoritative in PHYSICAL_DATA_MODEL.md §26 and PHYSICAL_LIFECYCLE_STATE_MACHINES.md §16. Display labels must not be used as stored enum values. Exact snapshot tokens are immutable; no “latest” resolution is permitted. No new tables/columns, DDL or migrations are approved.

## 4.13 P-03 Import & Data Quality owner contract — logical mapping constraints

The existing Import aggregates remain unchanged. The accepted P-03 contract is represented logically through existing import_job, staging_record, reconciliation_result, import_approval, import_manifest, import_report and the existing owner-local operation/history/inbox mechanisms.

- import_job retains its original identity and operation ID across retry/resume; its confirmed checkpoint and exact manifest/package fingerprint govern safe continuation.
- Cancellation/rejection is terminally available only before Applying; after Applying, stop requests route to reconciliation and cannot erase or reverse owner effects.
- Owner modules persist durable receipts locally. Import stores reconciliation outcomes/summaries, not owner receipts in a new central register and not foreign-module data.
- A ReconciliationRequired staging record is resolved only against a matching owner receipt and stable idempotency key. Unknown outcomes remain unresolved; confirmed no-effect permits same-key retry only.
- Reported requires final accounted outcomes for all staging records, confirmed owner operations, no open reconciliation/conflict, and an immutable report linked to the exact manifest fingerprint and approved preview snapshot.

Receipt metadata must be mapped to already-approved owner-local records during field-level reconciliation. No new table/column, field, central receipt ledger or event schema is approved by this section. No physical field mapping is inferred from this logical contract.

## P-04 field-semantics addendum

- Search retry semantics are logical job/attempt semantics: the same indexing job resumes only unconfirmed work against its pinned source revision, configuration version and visibility/ACL watermark. Configuration rollback creates and activates a new immutable version.
- Learning path state governs the availability of the exact path version and all attached steps. Step lifecycle is not cascaded by path suspension/retirement. Progress facts retain their original user/path/step binding; retention and erasure remain subject to LDM-OPEN-011.
- AI job lifecycle is distinct from provider/tool invocation outcomes. Invocation-level result and idempotency evidence must be represented using already-approved owner-local structures during field-level reconciliation; no physical field or table is inferred here. Unknown effects are not retryable until reconciled.
- Public projection and sitemap rebuilds have distinct logical attempt/version identities. Only the current successful build matching canonical source and visibility watermark is servable. Route Disabled reactivation requires fresh validation; Redirected and Rejected remain terminal.
- Governance completion is receipt-driven from the domain owner. Unknown result remains NeedsReconciliation; safe retry uses the original idempotency key. audit_event is append-only.

No field additions or physical storage mapping are approved by this addendum. No new tables/columns or event schemas.

## 4.14 P-05 cross-cutting field semantics

- Transition envelope fields are governed per transition code, not by a blanket all-fields-required rule. Actor, aggregate identity, transition code and occurrence/recording time are mandatory. operation_id is mandatory for side-effecting/retryable/orchestrated commands; correlation_id for multi-step/cross-module flows; causation_id for causally derived transitions.
- reason_code/text, decision_ref and context_snapshot_ref are conditional. The final transition registry must mark each field Required/Optional/NotApplicable per code. A missing Required value rejects the command; NotApplicable is omitted rather than filled with a fabricated default.
- aggregate_version_after belongs to mutable owner aggregates with a monotonic version owner. Immutable facts use stable fact identity and revision/snapshot. Derived projections use their own generation/build identity plus source watermark.
- Typed reference fields require a field-specific target-kind allowlist and owner resolver. Generic G-REF is notation only, not permission to accept arbitrary target kinds. Resolver failure, stale/wrong target or authorization uncertainty fails closed.
- Event emission is separately declared per transition code and approved producer/consumer edge. No universal event-per-transition rule is implied.
- Privacy minimization applies to transition context, event payload, audit and snapshots. No retention duration, erasure or legal-hold semantics are assigned; LDM-OPEN-011 remains deferred.
- These semantics do not add or imply physical columns. Existing field inventory remains unchanged; P-06 reconciles the 31 typed-reference field entries and the 104-table inventory, while resolver evidence and runtime/contract tests remain open. Per-transition Required/Optional/NotApplicable profiles are complete in LSM §20; TR-OPEN owner decisions are resolved at design level.

## 4.15 P-06 — dictionary and inventory reconciliation

- The physical dictionary continues to map **101/101** Entity Catalog IDs; no catalog row or physical structure is added by P-06.
- The authoritative PDM inventory contains 90 base tables plus 14 corrective structures (104 total). Typed-reference candidates are 31 field entries; the eight TR-OPEN decisions are policy gates, not additional reference fields.
- Field applicability for lifecycle transition context is deterministic by transition code. The common base fields and conditional operation/correlation/causation/reason/decision/snapshot fields follow PDM §28 and LSM §18; exact per-code profiles remain a P-06 owner-review item.
- No retention duration, erasure, anonymization or legal-hold rule is introduced. LDM-OPEN-011 remains blocking for personal-data lifecycle implementation.
- This is documentary mapping only. No DDL, database catalog, runtime or executable test evidence is claimed.

## 4.16 P-06 — accepted owner decisions and transition profile mapping

All 13 P-06 recommendations A were accepted on 2026-12-18. The normalized transition-code registry and complete per-code Required/Optional/NotApplicable field matrix are authoritative in PHYSICAL_LIFECYCLE_STATE_MACHINES.md §20 (306 codes / 50 aggregate kinds). This dictionary does not duplicate the matrix and does not add physical fields.

TR-OPEN-001..008 owner policy decisions are resolved at design level in PHYSICAL_TYPED_REFERENCE_REGISTRY.md §11. The 31 field-specific reference rows remain unchanged; resolver behavior, authorization/visibility checks and executable evidence remain gates. No new table, column, FK, event schema or retention rule is approved. LDM-OPEN-011 remains open.
