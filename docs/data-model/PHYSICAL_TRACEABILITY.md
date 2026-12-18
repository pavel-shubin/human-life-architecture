# HLA — физическая трассировка FR/NFR

**Документ:** HLA-PHYSICAL-TRACEABILITY  
**Версия:** 0.1.0  
**Дата:** 2026-12-17  
**Статус:** Draft — physical candidate mapping; not implementation evidence  
**Основание:** REQUIREMENTS.md 1.0.0; TRACEABILITY.md 1.0.0; PHYSICAL_DATA_MODEL.md 0.18.9; PHYSICAL_DATA_DICTIONARY.md 0.13.7.

## 1. Правила чтения

Трассировка связывает каждое требование с физическими кандидатами и будущим способом проверки. «Mapped» означает только документарное отображение. Это не означает, что constraint, authorization, workflow или runtime behavior реализованы. Кросс-модульные связи — typed references + owning-module resolver, не cross-schema FK.

## 2. Функциональные требования — 25/25

| ID | Physical candidate structures | Physical invariant / enforcement candidate | Future verification evidence |
|---|---|---|---|
| FR-001 | knowledge.knowledge_entity, entity_alias | immutable PK/public_id; UNIQUE(public_id); rename/alias does not change identity | ID stability and route resolution tests |
| FR-002 | knowledge.knowledge_entity, duplicate_candidate, merge_operation | one canonical registry; distinct duplicate pair; audited merge operation | duplicate/merge/reconciliation tests |
| FR-003 | knowledge.knowledge_entity | CHECK node_type_code K-01..K-09 | registry constraint and all-nine-type tests |
| FR-004 | graph.relation_group, relation_type, relation | relation_type FK to group; exactly eight approved groups | registry and relation type tests |
| FR-005 | graph.relation_type; admin.governance_request | owner module writes registry; delegated admin workflow; permission gate | authorized type create/deactivate tests |
| FR-006 | graph.relation_rationale, relation_provenance | rationale/provenance child rows attached to relation_version | provenance completeness tests |
| FR-007 | graph.relation_type; science.evidence_claim_association | distinct controlled relation/influence codes; no merged truth score | semantic distinction and endpoint tests |
| FR-008 | graph.graph_projection, relation, relation_version | three projections derive from same canonical relation source and watermark | projection equivalence/filter tests |
| FR-009 | knowledge.entity_version, graph.relation_version | UNIQUE(aggregate_id,version_no); immutable history | version history tests |
| FR-010 | knowledge.duplicate_candidate, merge_operation, entity_alias | source != target; merge preview/decision; aliases retained | duplicate detection/merge/redirect tests |
| FR-011 | editorial.submission, editorial_assignment, review, editorial_decision | state transitions via owner commands; immutable snapshots | workflow transition/permission tests |
| FR-012 | editorial.publication_event; public_view.public_read_model; search.search_document | public projections generated only from authoritative published visibility | anonymous leakage tests across APIs/search/facets/cache/graph |
| FR-013 | ingest.import_job, quarantine_object, staging_record, import_preview, import_approval, import_report | ordered quarantine→validate→stage→preview→approve→apply→report; apply permission | import lifecycle/archive safety tests |
| FR-014 | ingest.import_job, import_manifest, import_approval, reconciliation_result | UNIQUE(operation_id); exact fingerprint; idempotent apply and reconciliation | retry/partial failure/recovery tests |
| FR-015 | search.search_document, indexing_job, search_config_version | source version + visibility/ACL metadata; rebuild/deindex | relevance/language/ACL/workload benchmark |
| FR-016 | knowledge.knowledge_entity, graph.graph_projection | nine node types remain filterable independently | nine-type filter tests |
| FR-017 | ai.ai_job, ai.ai_suggestion, ai_review_outcome | AI output is proposal; canonical write requires human decision and separate owner command | no-write without approval tests |
| FR-018 | admin.audit_event; owner-local history/provenance | append-only audit event with actor/action/target/time/outcome/reason | audit completeness/access/tamper tests |
| FR-019 | content.content_item, content_revision, content_body, render_projection | one body per revision; output projections point to exact source checksum; ADR-005 format open | round-trip/rebuild determinism tests |
| FR-020 | learning.learning_path, learning_step, learning_progress, learning_progress_event | ordered steps; user-scoped progress; typed target refs | path order/progress isolation tests |
| FR-021 | iam.user_account, role, permission, access_grant, access_policy, policy_assignment | role XOR permission target; deny-by-default evaluator; scope allowlist | server-side authorization negative tests |
| FR-022 | iam.access_grant; editorial.* | technical admin role does not imply editorial grant | separation-of-duties tests |
| FR-023 | editorial.publication_event, publication_notice, publication_schedule, editorial_decision | correction/retraction/withdrawal/unpublish append events with actor/reason | publication lifecycle/history tests |
| FR-024 | knowledge.entity_alias; public_view.public_read_model, navigation_item, sitemap_entry | stable route resolution; projection routes not canonical IDs | direct URL/refresh/history/not-found tests |
| FR-025 | ai.ai_suggestion, ai.ai_provenance, ai_review_outcome, admin.audit_event | context/model/scenario provenance + human decision | suggestion provenance/decision tests |

## 3. Нефункциональные требования — 20/20

| ID | Physical candidate structures / controls | Invariant / design disposition | Future verification evidence |
|---|---|---|---|
| NFR-001 | 12 domain schemas + module contracts | one schema owner per domain; ops cross-cutting only | architecture dependency tests |
| NFR-002 | local FK, typed refs, unique/check constraints across knowledge/content/graph/science | local referential integrity plus owner resolvers; no cross-module FK | DB integrity and resolver tests |
| NFR-003 | iam.* grants/policies; application authorization boundary | deny-by-default, server-side authorization | authorization negative tests |
| NFR-004 | editorial.publication_event + public/search/graph projections | only published visibility enters public projections; projection ACL is derived | leakage tests on all public surfaces |
| NFR-005 | ingest quarantine/staging/validation/preview/approval | safe archive path/size/type checks before apply | malicious archive and limit tests |
| NFR-006 | admin.audit_event + owner-local event/provenance | append-oriented, restricted audit access | append-only and access tests |
| NFR-007 | no direct data table; public graph/list alternative contracts | WCAG 2.2 AA is a UI/runtime acceptance target | manual + automated accessibility evidence |
| NFR-008 | no direct data table; content/navigation metadata supports semantic UI | keyboard/focus/labels/contrast/reflow | keyboard and screen-reader tests |
| NFR-009 | search/graph/content indexes are candidates only | numeric targets after workload baseline | measured p95/p99 and workload report |
| NFR-010 | modular schema ownership/contracts | service split only by ADR and evidence | architecture review |
| NFR-011 | ops.backup_catalog + external backup storage | restore drill required; numeric RPO/RTO open | restore drill and measured RPO/RTO |
| NFR-012 | ops.health_snapshot, health observations, logs/metrics adapters | observability is cross-cutting; sampling/retention open | health/alert/projection-lag tests |
| NFR-013 | schema/migration ledger and storage ports | no absolute local paths; portable adapters | clean local install/portability test |
| NFR-014 | ai.ai_scenario, provider policy, job context | outbound transfer default-deny; allowlist only | outbound deny/allowlist tests |
| NFR-015 | owner-local provenance, merge/import/publication/relation records | provenance follows owning aggregate | provenance completeness audit |
| NFR-016 | deployment profiles and public_view schema | public target; local profile loopback-only by default | local/public deployment tests |
| NFR-017 | ops/network configuration and privileged route policy | local profile loopback-only; privileged endpoints private | port/interface scan and network tests |
| NFR-018 | render_projection, graph_projection, search_document, public_read_model | projections versioned, watermark-aware, rebuildable | rebuild/staleness consistency tests |
| NFR-019 | ai.* provider/tool boundaries + IAM | model has no DB credentials; tool calls inherit user permissions; approval before write | AI security/permission tests |
| NFR-020 | module schemas/contracts and migration/test tooling | automated dependency and contract checks | architecture and contract test suite |

## 4. Coverage summary and limitations

- FR: 25/25 mapped to physical candidate structures.
- NFR: 20/20 mapped to physical candidate structures or cross-cutting controls.
- No requirement is marked runtime-verified by this document.
- Numeric SLO/RPO/RTO, privacy retention/erasure, final search engine, final DB engine, content format, identity provider and detailed permission matrix remain open at their established gates.
- NFR-007/008 are not database properties; they are mapped to public experience contracts and future UI verification.
- NFR-009/011 have no invented numeric targets; evidence depends on later workload and recovery baseline.
- Mapped physical structures may change during FK/ER review. Any change must be reconciled with this matrix.

## 5. Change log

- 0.1.0 — initial row-level mapping of all 25 FR and 20 NFR to physical candidate structures and future evidence.
