# HLA — физические ER views и index-to-query map

**Документ:** HLA-PHYSICAL-ER-VIEWS  
**Версия:** 0.3.2  
**Дата:** 2026-12-19  
**Статус:** Draft — Mermaid source and candidate query/index mapping; renderer passed 9/9 Mermaid blocks in GitHub Actions run 16; DB not executed  
**Основание:** PHYSICAL_DATA_MODEL.md 0.18.9; PHYSICAL_DATA_DICTIONARY.md 0.13.7; PHYSICAL_INTEGRITY_MATRIX.md 0.5.0; PHYSICAL_ER_REGISTRY.md 0.4.2; LOGICAL_DATA_MODEL.md 0.3.0.

## 1. Scope and evidence

Диаграммы показывают локальные FK relationships и отдельные conceptual associations через typed references; cross-schema FK запрещены. Поэтому Mermaid relationship line сама по себе не доказывает наличие физического FK: тип связи должен читаться вместе с пояснением к соответствующему view и с PHYSICAL_INTEGRITY_MATRIX.md. Это не исчерпывающая схема всех колонок и не доказательство исполнимости DDL.

## 2. Knowledge, scientific profiles and graph

```mermaid
erDiagram
  KNOWLEDGE_ENTITY ||--o{ ENTITY_VERSION : versions
  KNOWLEDGE_ENTITY ||--o{ ENTITY_ALIAS : aliases
  KNOWLEDGE_ENTITY ||--o{ EXTERNAL_IDENTIFIER : identifiers
  KNOWLEDGE_ENTITY ||--o{ DUPLICATE_CANDIDATE : candidate_a
  KNOWLEDGE_ENTITY ||--o{ DUPLICATE_CANDIDATE : candidate_b
  KNOWLEDGE_ENTITY ||--o{ MERGE_OPERATION : merge_source_or_target
  KNOWLEDGE_ENTITY ||--o{ RETIRE_OPERATION : retire_history
  KNOWLEDGE_ENTITY ||--o| CLAIM_PROFILE : optional_profile
  KNOWLEDGE_ENTITY ||--o| HYPOTHESIS_PROFILE : optional_profile
  KNOWLEDGE_ENTITY ||--o| ARGUMENT_RECORD : optional_graph_profile
  KNOWLEDGE_ENTITY ||--o| EVIDENCE_RECORD : optional_graph_profile
  ARGUMENT_RECORD ||--|{ ARGUMENT_COMPONENT : components
  EVIDENCE_RECORD ||--|{ EVIDENCE_COMPONENT : components
  EVIDENCE_RECORD ||--o{ EVIDENCE_ASSESSMENT : assessments
  EVIDENCE_RECORD ||--o{ EVIDENCE_CLAIM_ASSOCIATION : claim_links
  RELATION_GROUP ||--o{ RELATION_TYPE : groups
  RELATION_TYPE ||--o{ RELATION : types
  RELATION ||--|{ RELATION_VERSION : versions
  RELATION_VERSION ||--o{ RELATION_RATIONALE : rationale
  RELATION_VERSION ||--o{ RELATION_PROVENANCE : provenance
```

**Typed refs, not FK:** Scientific profile rows reference canonical Knowledge Entity IDs; relation endpoints reference K-01..K-09; Evidence Claim Association references Claim Profile. K-04 Claim/Hypothesis and K-08 Argument/Evidence are mutually exclusive primary profile slots. Diagram edges express conceptual cardinality; slot consistency needs cross-row constraint enforcement.

## 3. Content and publication structure

```mermaid
erDiagram
  CONTENT_ITEM ||--|{ CONTENT_REVISION : revisions
  CONTENT_REVISION ||--|| CONTENT_BODY : canonical_body
  CONTENT_REVISION ||--o{ CONTENT_ELEMENT : elements
  CONTENT_ELEMENT o|--o{ CONTENT_ELEMENT : parent_child
  CONTENT_ITEM ||--o{ CONTENT_ENTITY_BINDING : entity_bindings
  CONTENT_ITEM ||--o{ PUBLICATION_HIERARCHY_NODE : hierarchy
  PUBLICATION_HIERARCHY_NODE o|--o{ PUBLICATION_HIERARCHY_NODE : parent_child
  CONTENT_ITEM ||--o{ LOCALIZATION_LINEAGE : locales
  CONTENT_REVISION ||--o{ CONTENT_ASSET_REFERENCE : asset_links
  MEDIA_ASSET ||--o{ CONTENT_ASSET_REFERENCE : reused_asset
  CONTENT_REVISION ||--o{ RENDER_PROJECTION : renderings
  CONTENT_ITEM ||--o{ PUBLICATION_EVENT : publication_history
```

**Typed refs, not FK:** Content Entity Binding references Knowledge Core; Publication Event ownership is Editorial Workflow and is shown only as a cross-module conceptual association. The canonical body payload format remains ADR-005 Open. Root sibling uniqueness and same-revision parent constraint are detailed in PHYSICAL_INTEGRITY_MATRIX.md.

## 4. Workflow, import, IAM, learning and AI

```mermaid
erDiagram
  USER_ACCOUNT ||--o{ EXTERNAL_IDENTITY : identities
  USER_ACCOUNT ||--o{ USER_SESSION : sessions
  USER_ACCOUNT ||--o{ CREDENTIAL_REFERENCE : credentials
  ROLE ||--o{ ROLE_PERMISSION : assignments
  PERMISSION ||--o{ ROLE_PERMISSION : assignments
  ACCESS_POLICY ||--o{ POLICY_ASSIGNMENT : assignments
  SUBMISSION ||--|| SUBMISSION_TARGET_SNAPSHOT : snapshot
  SUBMISSION ||--o{ EDITORIAL_ASSIGNMENT : assignments
  EDITORIAL_ASSIGNMENT ||--o{ REVIEW : reviews
  SUBMISSION ||--o{ EDITORIAL_DECISION : decisions
  SUBMISSION ||--o{ COI_DECLARATION : conflicts
  EDITORIAL_DECISION ||--o{ APPEAL : appeals
  IMPORT_JOB ||--|| IMPORT_MANIFEST : manifest
  IMPORT_JOB ||--o{ STAGING_RECORD : staging
  IMPORT_JOB ||--o{ VALIDATION_RESULT : validation
  IMPORT_JOB ||--o{ IMPORT_PREVIEW : previews
  IMPORT_PREVIEW ||--o{ IMPORT_APPROVAL : approvals
  IMPORT_JOB ||--o{ RECONCILIATION_RESULT : reconciliation
  IMPORT_JOB ||--o{ IMPORT_REPORT : reports
  LEARNING_PATH ||--|{ LEARNING_STEP : steps
  LEARNING_PATH ||--o{ LEARNING_PROGRESS : progress
  AI_JOB ||--o{ AI_TOOL_INVOCATION : tools
  AI_JOB ||--o{ AI_SUGGESTION : suggestions
  AI_SUGGESTION ||--o{ AI_REVIEW_OUTCOME : decisions
```

**Typed refs, not FK:** Submission target, Learning step target, Learning progress path_ref, Grant subject/scope and AI context are owner-resolved typed references. The LEARNING_PATH → LEARNING_PROGRESS edge is a conceptual path_ref association, not a local FK. Audit Event target is an opaque stable reference. No cross-module FK is implied.

## 5. Candidate index-to-query map

Index definitions remain candidates until real query workload and cardinality evidence exist. This table maps expected query families, not measured optimization.

| Query family | Candidate source | Candidate index | Filter/order intent | Evidence gate |
|---|---|---|---|---|
| Resolve canonical entity by public ID | knowledge.knowledge_entity | UNIQUE(public_id) | exact lookup | uniqueness and route tests |
| List entities by type/lifecycle | knowledge.knowledge_entity | (node_type_code,lifecycle_state) | typed catalog filters | representative explain/benchmark |
| Entity version history | knowledge.entity_version | UNIQUE(entity_id,version_no); (entity_id,recorded_at DESC) | history ordered newest first | history query plan |
| Resolve alias | knowledge.entity_alias | active unique(namespace,normalized_value,locale); (entity_id) | route resolution | collision/redirect tests |
| External identifier lookup | knowledge.external_identifier | unique(namespace,provider,identifier_value) where guaranteed | provider lookup | provider uniqueness policy |
| Content revisions by locale | content.content_revision | UNIQUE(content_id,locale,revision_no) | revision chain | revision retrieval plan |
| Content hierarchy siblings | content.publication_hierarchy_node | unique(content_id,parent_scope,sibling_order) candidate | ordered children incl roots | root/non-root uniqueness test |
| Content element traversal | content.content_element | (revision_id,parent_element_id,ordinal) | ordered nested structure | recursive traversal plan |
| Asset references by asset | content.content_asset_reference | (asset_id) | reverse asset usage | reference query plan |
| Claim/Evidence assessments | science.epistemic_assessment, evidence_assessment | (claim_entity_ref,recorded_at DESC); (evidence_id,assessed_at DESC) | assessment history | workload benchmark |
| Argument components | science.argument_component | UNIQUE(argument_id,ordinal) | ordered premise/conclusion | aggregate load plan |
| Relation adjacency | graph.relation | (source_entity_ref,relation_type_id); (target_entity_ref,relation_type_id) | outgoing/incoming neighbors | graph traversal workload |
| Relation history | graph.relation_version | UNIQUE(relation_id,version_no) | version history | history plan |
| Editorial queue | editorial.submission, editorial_assignment | (state_code,submitted_at); (submission_id,state_code) | work queue | role/queue workload |
| Review history | editorial.review | (assignment_id,recorded_at) | chronological reviews | query plan |
| Import job dashboard | ingest.import_job | (state_code,created_at DESC) | active/recent jobs | dashboard workload |
| Staging dedupe | ingest.staging_record | UNIQUE(job_id,record_kind,external_key) | idempotent staging | import scale test |
| Import issues | ingest.data_quality_issue | (job_id,state_code,severity) | issue triage | issue workload |
| Search document retrieval | search.search_document | FTS GIN + source/version unique | text + visibility/locale filters | language/ACL benchmark; ADR-011 |
| Learning progress | learning.learner_progress | UNIQUE(user_ref,path_ref,step_ref) | user/path/step state | concurrency and privacy tests |
| AI job status | ai.ai_job | (state_code,started_at) + UNIQUE(operation_id) | queue/idempotency | queue workload |
| AI suggestions per target | ai.ai_suggestion | (target_kind,target_ref,state_code) | review queue | target review workload |
| Audit subject timeline | admin.audit_event | (subject_kind,subject_ref,recorded_at DESC) | audit history | audit workload/security gate |
| Audit operation lookup | admin.audit_event | (operation_id); (actor_kind,actor_ref,recorded_at DESC) | correlation and actor history | audit query plan |
| Operational health timeline | ops.health_snapshot | (component_code,observed_at DESC) | health history | sampling/retention baseline |

No index is marked optimal or final. Index count, composite order, partial predicates, FTS configuration, partitioning and storage choice require actual query plans, language tests and workload baseline. Do not add indexes solely because they appear in this candidate map.

## 6. Static validation checklist

- [x] Diagram sources cover Knowledge/Science/Graph, Content and workflow/supporting modules.
- [x] Cross-module associations are explicitly labeled as typed refs, not FK.
- [x] K-04/K-08 XOR caveat is visible.
- [x] Content root/same-revision constraints point to integrity matrix.
- [x] Candidate index families are connected to named query families.
- [x] Mermaid rendering — pinned Mermaid CLI 11.4.2 rendered all 9 repository Mermaid blocks in GitHub Actions run 16 (6 architecture + 3 ER).
- [ ] SQL/DDL compilation — not run.
- [ ] EXPLAIN/query plan and workload benchmark — not run.
- [ ] Referential integrity/concurrency tests — not run.

## 7. Change log

- 0.1.0 — initial physical ER views and candidate index-to-query map.


## 8. Compact-view decision and exhaustive crosswalk

The owner-approved compact thematic ER-view approach remains in force. Current-version reconciliation against PHYSICAL_DATA_MODEL.md 0.18.9 and PHYSICAL_ER_REGISTRY.md 0.4.2 identifies 63 unique diagram entities across three overview views, 56 relationship edges, and 104 candidate tables in the exhaustive registry. All 63 diagram entities map to registry tables after correcting LEARNING_PROGRESS and AI_TOOL_INVOCATION. The remaining 41 registry tables are intentionally not separate nodes in the compact views.

The complete static inventory contains 104/104 candidate tables with schema, module owner and reference classification; 60 local-FK candidate constraints; 31 field-specific typed-reference contracts; and 9 typed/no-direct-FK matrix rows as an enforcement crosswalk. The registry is static evidence, not executable or database-verified. Mermaid rendering passed 9/9 blocks; FK column-level reconciliation is separately documented. PM-AUD-012 remains Partially Addressed, not Passed.

- 0.2.0 — records owner-approved compact views + exhaustive static ER registry crosswalk.


## 9. FK column reconciliation reference

The static FK column crosswalk is maintained in `PHYSICAL_FK_COLUMN_RECONCILIATION.md` 0.1.1. It reconciles 60 local FK constraints, 63 column memberships and 60 distinct child columns across the physical inventory and integrity matrix with no missing or extra columns. PM-AUD-006 is addressed at documentary/static level. This does not constitute Mermaid rendering or DB/DDL validation.


## 10. Current-version diagram-to-registry reconciliation — 2026-12-19

- Sources: PHYSICAL_DATA_MODEL.md 0.18.9; PHYSICAL_ER_REGISTRY.md 0.4.2; this document's three Mermaid ER views.
- Diagram count: 3; unique diagram entities: 63; relationship lines: 56.
- Registry inventory: 104/104 schema-qualified candidate tables, reconciled statically with the physical model and lifecycle/provenance inventory.
- Diagram entity mapping: 63/63 exact table-name matches after correcting `LEARNER_PROGRESS` → `LEARNING_PROGRESS` (`learning.learning_progress`) and `TOOL_INVOCATION` → `AI_TOOL_INVOCATION` (`ai.ai_tool_invocation`).
- Compact-view omission: 41/104 registry tables are not separate diagram nodes by design; the exhaustive registry remains the completeness source. No decision to expand the diagrams was made.
- The 56 diagram relationship lines are overview/cardinality assertions, not a one-to-one rendering of all 60 local-FK constraints. Exact FK-column reconciliation remains in PHYSICAL_FK_COLUMN_RECONCILIATION.md 0.1.1; typed references and cross-module conceptual links must not be interpreted as cross-schema FKs.
- Mermaid render execution passed 9/9 blocks (GitHub Actions run 16). PostgreSQL/DDL validation and runtime referential-integrity tests remain pending. No database validity is claimed.


## 10.1 FK-edge crosswalk and conceptual associations — 2026-12-19

A static comparison of the three ER views with PHYSICAL_INTEGRITY_MATRIX.md 0.5.0 found:
- 60 local-FK constraint rows, representing 58 unique parent/child table pairs.
- 56 Mermaid relationship lines and 55 unique table pairs; the two DUPLICATE_CANDIDATE edges represent the two distinct candidate_a/candidate_b roles.
- Six diagram associations are conceptual typed references, not local FKs:
  - knowledge.knowledge_entity → science.claim_profile;
  - knowledge.knowledge_entity → science.hypothesis_profile;
  - knowledge.knowledge_entity → science.argument_record;
  - knowledge.knowledge_entity → science.evidence_record;
  - content.content_item → editorial.publication_event;
  - learning.learning_path → learning.learning_progress.
- Nine unique local-FK parent/child pairs are intentionally not shown as separate diagram edges: science.evidence_component → science.evidence_assessment; science.citation → science.source_locator; graph.relation_type → graph.relation_version; editorial.publication_event → editorial.publication_notice; editorial.submission → editorial.publication_schedule; ingest.import_job → ingest.quarantine_object; ingest.staging_record → ingest.validation_result; ingest.import_job → ingest.data_quality_issue; ingest.staging_record → ingest.data_quality_issue.
- The integrity matrix and FK-column reconciliation remain authoritative for exact constraints and columns. Compact ER views are not a complete FK drawing; the exhaustive registry is the table-inventory completeness source.

This is static documentary reconciliation only. No database catalog, DDL execution or runtime referential-integrity test was performed.


## 12. Mermaid render execution — 2026-12-19

Pinned Mermaid CLI 11.4.2 rendered all 9 fenced Mermaid blocks in the repository successfully: 6 diagrams in ARCHITECTURE_SPECIFICATION.md and 3 diagrams in this ER view document. GitHub Actions run 16 completed successfully; SVG artifact hla-mermaid-rendered-16 (ID 17268252467) was uploaded. The ER node-to-registry validation also passed at 63/63. This is source/render evidence only; no PostgreSQL, DDL or runtime FK validation was performed.
