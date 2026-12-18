# AZH — матрица lifecycle-состояний и переходов агрегатов

**Документ:** AZH-PHYSICAL-LIFECYCLE-STATE-MACHINES  
**Версия:** 0.10.8  
**Дата:** 2026-12-18  
**Статус:** Draft — candidate owner-module state-machine contracts; not approved as a complete physical-model baseline  
**Основание:** MODULE_CONTRACTS.md 1.0.6; WORKFLOWS.md 1.0.5; PHYSICAL_DATA_MODEL.md 0.18.5; PHYSICAL_DATA_DICTIONARY.md 0.13.5; PHYSICAL_CORRECTIVE_DESIGN.md 0.7.3; PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.4.2; PHYSICAL_EVENT_CONTRACTS.md 1.1.5.

## 1. Назначение и границы

Документ переводит принятый принцип owner-local lifecycle в проверяемые кандидаты state machines для всех 12 доменных модулей. Для каждого aggregate kind задаются состояния, допустимые команды/переходы, полномочия, guards, причины/доказательства, эффекты, события, правила версий, идемпотентность и provenance.

Это проектный контракт, а не описание работающей системы. Названия capability ниже — логические permission keys-кандидаты, не существующая IAM-реализация. Точная гранулярность, scope, делегирование и separation of duties требуют ADR-010 и уточнения IAM contract.

Не всякая запись является stateful aggregate. Неизменяемые review, decision, assessment, citation, progress-event, audit и provenance facts создаются append-only командами; им не назначается искусственный Draft/Active/Deleted lifecycle. Состояние search/public projection описывает пригодность производного представления, но не меняет каноническое состояние источника.

## 2. Универсальный контракт перехода

Каждый переход выполняется только командой owning module. Межмодульная оркестрация использует operation_id и локальные транзакции; distributed transaction не предполагается.

### 2.1 Обязательные атрибуты

| Атрибут | Требование |
|---|---|
| aggregate_kind / aggregate_ref | Конечный allowlist модуля; ref разрешается только owner-local resolver. |
| from_state / to_state | Состояния конкретного aggregate kind; from_state = NULL только при создании. |
| transition_code | Стабильный код команды, не свободный текст. |
| operation_id | Обязательный idempotency key. Точный replay возвращает прежний результат; тот же ключ с другим payload отклоняется. |
| correlation_id / causation_id | Обязательны для orchestrated/cause-derived transitions. |
| actor_kind / actor_ref | Обязательны для user/service/registered system actor; service actor не обходит guards. |
| occurred_at / recorded_at | Оба обязательны и имеют разный смысл. |
| reason_code / reason_text | Обязательны для privileged, exceptional, terminal, revoke, retire, merge, retract, override и emergency transitions. |
| decision_ref | Обязателен при формальном editorial/scientific/governance/security decision. |
| aggregate_version_after | Строго монотонная версия; expected_version защищает от lost update. |
| context_snapshot_ref / checksum | Обязательны, когда решение зависит от точной версии источника, пакета, политики или набора входов. |

### 2.2 Атомарность и общие инварианты

1. Команда повторно проверяет authentication, authorization, resource scope и текущую версию на сервере.
2. Owner resolver проверяет существование, принадлежность, aggregate_kind и допустимость текущего состояния.
3. Guards выполняются до изменения; неопределённость трактуется fail-closed.
4. В одной локальной транзакции фиксируются новое состояние, aggregate version, immutable transition row, требуемая version/provenance запись и producer-local outbox event — только если соответствующий event contract утверждён.
5. Ошибка обязательного локального шага откатывает всю локальную транзакцию.
6. Точный replay с тем же operation_id не создаёт второй переход; повтор с конфликтующим payload отклоняется.
7. Stale expected_version отклоняется; last-write-wins запрещён.
8. Переходы не редактируются и не удаляются. Исправление — новая компенсирующая запись/команда.
9. Внешний side effect не считается атомарным с локальной транзакцией; нужны отдельный idempotency key и reconciliation.
10. Ни роль UI, ни назначение actor, ни факт получения события не заменяют повторную авторизацию владельцем.

### 2.3 Общие capability keys — кандидаты

| Семейство | Назначение |
|---|---|
| iam.account.manage / iam.credential.manage | Аккаунты и credential lifecycle |
| iam.grant.manage / iam.policy.manage / iam.session.revoke | Grants, policies, sessions |
| knowledge.entity.create / edit / merge / retire / resolve | Canonical identity, duplicate, merge, retirement |
| content.item.create / edit / freeze / rights.review | Content, revisions, assets and rights |
| science.record.create / edit / assess / supersede / method.manage | Scientific records and methods |
| graph.relation.create / edit / retire / taxonomy.manage | Relations and relation taxonomy |
| editorial.submit / triage / assign / review / decide / publish / emergency_unpublish / appeal.review | Editorial workflow |
| ingest.archive.receive / inspect / validate / stage / approve_apply / reconcile / cancel | Import pipeline |
| search.config.manage / index.run / index.retry | Search configuration and indexing |
| learning.path.create / edit / publish / progress.record | Learning paths and progress |
| ai.scenario.manage / job.run / suggestion.decide / tool.invoke | AI scenarios, jobs and tools |
| public.projection.build / route.manage | Public projections and routes |
| admin.governance.request / review / settings.manage / audit.read | Governance and administration |

Это не финальная permission matrix. Deny-overrides-allow, resource scope, separation of duties, COI, MFA/step-up и emergency policy остаются обязательными guard classes и требуют ADR-010.

### 2.4 Классы guards

- G-AUTH: authenticated actor; capability and resource scope; deny wins.
- G-OWNER: aggregate resolves inside the owning module and matches aggregate_kind.
- G-VERSION: expected version matches; transition is legal from current state.
- G-SNAPSHOT: exact immutable source/snapshot/version/checksum matches reviewed object.
- G-POLICY: lifecycle, visibility, privacy, legal hold, rights and safety policy pass; unknown means deny.
- G-SOD: separation of duties and conflict-of-interest constraints pass.
- G-IDEMP: operation_id is new or exact replay; conflicting replay rejected.
- G-REF: typed refs resolve through field-specific owner contracts; type, lifecycle, visibility and permissions pass.
- G-CONSUMER: mandatory consumer/reference families have terminal outcomes or explicit owner-approved exception.
- G-QUARANTINE: untrusted input remains isolated until inspection/validation passes.

События в матрице — candidate domain facts. Публикация event допускается только после согласования имени, schema и producer/consumer edge в PHYSICAL_EVENT_CONTRACTS.md. Отсутствие event contract не отменяет owner-local transition history.

## 3. Матрица по 12 модулям

### 3.1 Identity & Access — iam

| Aggregate kind | Состояния | Допустимые переходы | Полномочие и guards |
|---|---|---|---|
| user_account | Pending, Active, Suspended, Locked, Deactivated | create ∅→Pending; activate Pending→Active; suspend Active→Suspended; reinstate Suspended→Active; lock Active→Locked; unlock Locked→Active; deactivate Pending/Active/Suspended/Locked→Deactivated | iam.account.manage; G-AUTH/G-OWNER/G-VERSION; activation requires verified enrollment; suspend/lock/deactivate require reason. Deactivated terminal for login; recovery policy must be explicit. |
| credential_reference | PendingVerification, Active, Expired, Revoked, Compromised | register ∅→PendingVerification; verify→Active; expire Active→Expired; revoke PendingVerification/Active/Expired→Revoked; compromise Active→Compromised; revoke_compromised Compromised→Revoked | iam.credential.manage; G-AUTH/G-VERSION/G-IDEMP; proof of control required for verify; old and new credential transitions are separate aggregates and never one `rotate` transition; secrets never enter history/audit; Compromised cannot return to Active. |
| access_grant | Pending, Active, Suspended, Revoked, Expired | request ∅→Pending; approve Pending→Active; suspend Active→Suspended; reinstate Suspended→Active; revoke Pending/Active/Suspended→Revoked; expire Active→Expired | iam.grant.manage; G-AUTH/G-SOD/G-VERSION/G-IDEMP; Role XOR Permission; exact target version; global/module/resource scope; valid_from inclusive/valid_until exclusive; expiry checked synchronously; no self-grant; only Active within interval contributes permission; Revoked/Expired terminal. |
| access_policy | Draft, Active, Superseded, Retired | create ∅→Draft; activate Draft→Active; supersede Active→Superseded; retire Draft/Superseded→Retired | iam.policy.manage; G-AUTH/G-VERSION/G-IDEMP; declarative rules schema validated; deny-overrides-allow; activated version immutable; new version for changes; Superseded blocks new assignments but preserves existing exact-version assignments; Retired immediately disables all use and fails closed. |
| policy_assignment | Pending, Active, Suspended, Revoked, Expired | assign ∅→Pending; activate Pending→Active; suspend Active→Suspended; reinstate Suspended→Active; revoke Pending/Active/Suspended→Revoked; expire Active→Expired | iam.policy.assign; G-AUTH/G-SOD/G-REF/G-VERSION/G-IDEMP; exact policy version; global/module/resource scope; independent validity; assignment constrains but never grants permission; expiry synchronous. |
| user_session | Active, Revoked, Expired | establish ∅→Active; revoke Active→Revoked; expire Active→Expired | iam.session.revoke or authenticated self-revoke; G-AUTH/G-VERSION; revocation applies to every subsequent protected request; terminal states. |

**Модульные инварианты:** deny-by-default; session/grant/policy revocation and validity expiry are enforced synchronously at the authorization boundary, even if downstream invalidation is asynchronous. Active grants and assignments resolve against exact pinned versions. A policy assignment constrains requests; it never grants a permission. Domain workflow approval has no implicit IAM side effect. Policy priority cannot override deny. System administrator receives no scientific/editorial permission by implication.

**Approved IAM-02 scope contract:** global requires NULL scope_ref; module uses a registered module code from the approved 12-module registry; resource uses a stable typed reference resolved by the owning module. Organization/group/tenant scopes remain excluded. valid_from is inclusive; valid_until is exclusive; NULL valid_until means no scheduled end. A background expiry transition is history/operations only, never the security enforcement mechanism. Superseded blocks new policy assignments but preserves existing exact-version assignments; Retired immediately disables the policy for all requests, including existing assignments, until explicit replacement or revocation.

### 3.2 Knowledge Core — knowledge

| Aggregate kind | Состояния | Допустимые переходы | Полномочие и guards |
|---|---|---|---|
| knowledge_entity | Active, Protected, Retired, Merged | register ∅→Active; protect Active→Protected; unprotect Protected→Active; retire Active→Retired only when retire_operation completes; merge_source Active→Merged atomically with active entity_resolution | knowledge.entity.create/edit/retire/merge; G-AUTH/G-OWNER/G-VERSION/G-POLICY/G-IDEMP; fixed K-01..K-09 registry; stable ID immutable. Protected blocks merge/retire until its imposing authority releases protection and all independent holds clear. Retire in-flight lock is derived from retire_operation Applying/NeedsReconciliation, not an entity state. Retired/Merged terminal; no direct restore/unmerge. Merge requires distinct same-type entities, canonical Active target, no cycle, and same-local-transaction resolution activation.
| entity_alias | PendingReview, Active, Rejected, Retired | propose ∅→PendingReview; approve→Active; reject→Rejected; retire Active→Retired | knowledge.entity.edit/resolve; G-AUTH/G-REF/G-VERSION; no ambiguous collision; distinct from external identifier and public route alias. |
| external_identifier | PendingVerification, Active, Rejected, Revoked | register ∅→PendingVerification; verify→Active; reject→Rejected; revoke Active→Revoked | knowledge.entity.edit/resolve; G-AUTH/G-VERSION; namespace/provider uniqueness and ownership evidence required; no implicit merge. |
| duplicate_candidate | Open, UnderReview, Confirmed, Dismissed, Superseded | detect ∅→Open; review Open→UnderReview; confirm UnderReview→Confirmed; dismiss Open/UnderReview→Dismissed; supersede Open/UnderReview→Superseded | knowledge.entity.resolve; G-AUTH/G-REF/G-SNAPSHOT/G-VERSION; comparison evidence pinned; Confirmed is not a merge command. |
| merge_operation | Proposed, Approved, Applying, NeedsReconciliation, Completed, Rejected, Cancelled, Failed | propose ∅→Proposed; approve Proposed→Approved; start Approved→Applying; partial Applying→NeedsReconciliation; resume NeedsReconciliation→Applying; complete Applying/NeedsReconciliation→Completed; reject Proposed→Rejected; cancel Proposed/Approved→Cancelled; fail Applying→Failed | knowledge.entity.merge; G-AUTH/G-SOD/G-VERSION/G-SNAPSHOT/G-POLICY; same node type by default; source != target; no cycles; versions and impact manifest pinned; G-CONSUMER required before Completed. No direct unmerge; repair is compensating operation. |
| retire_operation | Proposed, Approved, Applying, NeedsReconciliation, Completed, Rejected, Cancelled | propose ∅→Proposed; approve→Approved; apply→Applying; partial→NeedsReconciliation; resume→Applying; complete→Completed; reject/cancel before apply | knowledge.entity.retire; G-AUTH/G-SOD/G-SNAPSHOT/G-POLICY; reason, impact, legal/hold checks; historical IDs remain resolvable; no physical erase. |
| merge_consumer_status | Pending, Processing, Terminal, Blocked, Failed | begin Pending→Processing; acknowledge Processing→Terminal; block Pending/Processing→Blocked; fail Processing→Failed; retry Failed/Blocked→Processing | Knowledge Core orchestration only; G-OWNER/G-VERSION/G-IDEMP; registry family must be pinned; terminal disposition = Preserved, RetargetedInNewVersion, ReviewRequired, Invalidated or NotApplicableApproved; no consumer-owned writes. |

**Инварианты (LSM-XW-004 owner decision):**
- Canonical entity states are exactly Active, Protected, Retired, Merged. Retiring is not an entity state; retire_operation is the sole source of retirement progress.
- Protected is non-destructive protection. While effective, it blocks entity mutation, merge and retirement; unprotect requires release by the imposing authority. No hold override is implied.
- Retire operation Applying/NeedsReconciliation creates an operation-derived mutation lock while entity remains Active. Completion atomically records Active→Retired, retire_operation completion and retired_at; the precise operation/receipt state machine remains LSM-XW-006.
- Merge atomically records source Active→Merged and activates entity_resolution; target must be canonical Active, same node type by default, and not Protected/Retired/Merged. Redirects are acyclic; no direct unmerge.
- retired_at is non-NULL iff Retired. Merged resolution is never represented as alias or retired_at.
- Resolver returns requested ID and canonical resolved ID separately, plus source lifecycle/resolution status and resolution version. Historical reads remain subject to authorization/privacy; new references to retired/merged sources are rejected or resolved only by field-specific owner contracts.
- Alias, external identifier and public route alias remain distinct. Consumer retargets only through its own command, new version and provenance.

### 3.3 Content Management — content

| Aggregate kind | Состояния | Допустимые переходы | Полномочие и guards |
|---|---|---|---|
| content_item | Draft, Active, Frozen, Retired | create ∅→Draft; activate Draft→Active; freeze Active→Frozen; reopen Frozen→Active only as a new working revision/branch; retire Draft/Active/Frozen→Retired | content.item.create/edit/freeze; G-AUTH/G-VERSION/G-POLICY; one canonical source; freeze pins revision/checksum; history and publication refs preserved. |
| content_revision | Draft, Validated, Frozen, Superseded, Withdrawn | create ∅→Draft; validate Draft→Validated; freeze Validated→Frozen; supersede Draft/Validated/Frozen→Superseded only if successor exists; withdraw Draft/Validated→Withdrawn | content.item.edit/freeze; G-AUTH/G-SNAPSHOT/G-VERSION; monotonic revision number; Frozen immutable; ADR-005 payload format remains Open. Publication state belongs to Editorial Workflow. |
| media_asset | lifecycle: Active, Retired; scan_status and rights_status are independent dimensions; availability is derived per use context | create/ingest→Active; retire Active→Retired. Scan and rights transitions are independently specified in §13.1–13.2; availability is evaluated under §13.4, not transitioned or directly written. | content asset/rights capabilities; G-AUTH/G-QUARANTINE/G-POLICY/G-VERSION; quarantine is handling condition; only current checksum-bound Passed + context-eligible rights + retrievable storage + no hold can permit use. |
| content_asset_reference | Pending, Active, Invalidated, Removed | attach ∅→Pending; validate→Active; invalidate Active→Invalidated; remove Pending/Active/Invalidated→Removed | content.item.edit; G-AUTH/G-REF/G-VERSION; target asset Available; removal preserves historical revision binding. |
| localization_lineage | Draft, InProgress, ReviewRequired, Aligned, Superseded, Discontinued | create ∅→Draft; start→InProgress; submit_review→ReviewRequired; align→Aligned; supersede any nonterminal→Superseded; discontinue Draft/InProgress/ReviewRequired/Aligned→Discontinued | content.item.edit; G-AUTH/G-SNAPSHOT/G-VERSION; source revision pinned; source change invalidates alignment and requires review. |

**Инварианты:** rendered HTML/search docs are projections. Content cannot publish independently; Editorial Workflow authorizes publication of an exact frozen revision.

### 3.4 Epistemic & Scientific Apparatus — science

| Aggregate kind | Состояния | Допустимые переходы | Полномочие и guards |
|---|---|---|---|
| claim_profile | Draft, Active, Superseded, Withdrawn | create ∅→Draft; activate→Active; supersede Active→Superseded; withdraw Draft/Active→Withdrawn | science.record.create/edit; G-AUTH/G-REF/G-VERSION; K-04 slot enforces Claim XOR Hypothesis; canonical identity belongs to Knowledge Core. |
| hypothesis_profile | Draft, Active, Superseded, Withdrawn | create ∅→Draft; activate→Active; supersede Active→Superseded; withdraw Draft/Active→Withdrawn | science.record.create/edit; same K-04 XOR and immutable history. |
| argument_record | Draft, Complete, UnderReview, Accepted, Superseded, Withdrawn | create ∅→Draft; validate_complete Draft→Complete; submit_review→UnderReview; accept UnderReview→Accepted; supersede Complete/UnderReview/Accepted→Superseded; withdraw Draft/Complete→Withdrawn | science.record.create/edit/assess; G-AUTH/G-REF/G-VERSION/G-SNAPSHOT; Complete requires Premise and Conclusion; K-08 slot enforces Argument XOR Evidence when represented as K-08; Accepted is scoped to named policy, not universal truth. |
| evidence_record | Draft, Validated, Assessed, Superseded, Withdrawn | create ∅→Draft; validate→Validated; assess Validated→Assessed; supersede Validated/Assessed→Superseded; withdraw Draft/Validated/Assessed→Withdrawn | science.record.create/edit/assess; G-AUTH/G-REF/G-SNAPSHOT/G-VERSION; source/citation/locator provenance explicit; Evidence may exist without K-08 node; assessment is not truth. |
| evidence_claim_association | Proposed, Active, Challenged, Superseded, Withdrawn | propose ∅→Proposed; activate→Active; challenge Active→Challenged; resolve Challenged→Active or Superseded; withdraw Proposed/Active/Challenged→Withdrawn | science.record.edit/assess; G-AUTH/G-REF/G-SNAPSHOT/G-VERSION; eligible Claim and Evidence endpoints; rationale and evidence snapshot pinned. |
| source_profile | Draft, Verified, Restricted, Superseded, Withdrawn | create ∅→Draft; verify→Verified; restrict Verified→Restricted; reinstate Restricted→Verified; supersede Verified/Restricted→Superseded; withdraw Draft/Verified/Restricted→Withdrawn | science.record.create/edit; G-AUTH/G-REF/G-VERSION; references canonical K-07 in Knowledge Core; source identity not duplicated. |
| assessment_method | Draft, Active, Deprecated, Retired | create ∅→Draft; activate→Active; deprecate Active→Deprecated; retire Draft/Deprecated→Retired | science.method.manage; G-AUTH/G-SOD/G-VERSION; method frozen when used; existing assessments pin method snapshot. |

**Append-only scientific facts:** evidence_assessment, citation, argument_component and provenance facts are immutable/versioned. Correction appends a superseding record/version. Epistemic status, evidence quality, consensus and editorial publication are separate dimensions.

### 3.5 Graph & Relations — graph

| Aggregate kind | Состояния | Допустимые переходы | Полномочие и guards |
|---|---|---|---|
| relation_group | Draft, Active, Deprecated, Retired | create ∅→Draft; activate→Active; deprecate Active→Deprecated; retire Draft/Deprecated→Retired | graph.relation.taxonomy.manage; G-AUTH/G-SOD/G-VERSION; preserve approved eight relation groups; no silent reinterpretation. |
| relation_type | Draft, Active, Deprecated, Retired | create ∅→Draft; activate→Active; deprecate Active→Deprecated; retire Draft/Deprecated→Retired | graph.relation.taxonomy.manage; G-AUTH/G-SOD/G-VERSION; validate group, endpoint constraints, inverse/symmetry; existing relations pin type version. |
| relation | Draft, Validated, Active, Challenged, Superseded, Retired | create ∅→Draft; validate→Validated; activate→Active; challenge Active→Challenged; resolve Challenged→Active or Superseded; supersede Active/Challenged→Superseded; retire Draft/Validated/Active/Challenged→Retired | graph.relation.create/edit/retire; G-AUTH/G-REF/G-SNAPSHOT/G-VERSION; endpoints and relation type constraints pass; changes append relation_version and rationale/provenance. |

**Инварианты:** graph projection disposable. Endpoint merge/retire triggers owner-mediated reconciliation. Graph does not mutate Knowledge Core entities. Taxonomy belongs to Graph; Admin can only initiate delegated governance.

### 3.6 Editorial Workflow — editorial

| Aggregate kind | Состояния | Допустимые переходы | Полномочие и guards |
|---|---|---|---|
| submission | Draft, Submitted, InTriage, InReview, ChangesRequested, Resubmitted, Approved, Scheduled, Published, Corrected, Retracted, Rejected, Withdrawn, Unpublished | create ∅→Draft; submit Draft→Submitted; triage Submitted/Resubmitted→InTriage; start_review→InReview; request_changes InReview→ChangesRequested; resubmit→Resubmitted; approve InReview→Approved; reject InTriage/InReview→Rejected; schedule Approved→Scheduled; publish Approved/Scheduled→Published; correct Published→Corrected; publish_corrected Corrected→Published (new snapshot); retract Published/Corrected→Retracted; unpublish Published/Corrected→Unpublished; withdraw Draft/Submitted/ChangesRequested/Approved/Scheduled→Withdrawn under policy | editorial.submit/triage/assign/review/decide/publish/emergency_unpublish; G-AUTH/G-SOD/G-SNAPSHOT/G-POLICY/G-VERSION; submitted snapshot immutable; assignment and COI before reviewer access; reviewer cannot publish; formal decision/rationale and exact frozen revision required. Retracted terminal except append-only annotation. Unpublished requires new explicit republish action. |
| editorial_assignment | Proposed, Active, Completed, Revoked, ConflictBlocked | assign ∅→Proposed; accept→Active; complete Active→Completed; revoke Proposed/Active→Revoked; block_conflict Proposed/Active→ConflictBlocked | editorial.assign; G-AUTH/G-SOD/G-REF/G-VERSION; reviewer eligibility and COI before access; conflict block prevents review access; reassignment is a new assignment. |
| appeal | Submitted, AdmissibilityReview, AcceptedForReview, RejectedAsInadmissible, Decided, Withdrawn | submit ∅→Submitted; triage→AdmissibilityReview; admit→AcceptedForReview; reject_inadmissible→RejectedAsInadmissible; decide→Decided; withdraw Submitted/AdmissibilityReview→Withdrawn | editorial.appeal.review; G-AUTH/G-SOD/G-SNAPSHOT/G-VERSION; independent reviewer where required; grounds/evidence pinned; original decision not overwritten. |
| publication_schedule | Draft, Scheduled, Cancelled, Executed, Failed | create ∅→Draft; schedule→Scheduled; cancel Scheduled→Cancelled; execute Scheduled→Executed; fail Scheduled→Failed; retry Failed→Scheduled as new attempt | editorial.publish; G-AUTH/G-SNAPSHOT/G-POLICY/G-VERSION; approved decision and exact revision; execution rechecks permissions/eligibility; failure does not publish. |

**Инварианты:** Published binds an exact frozen revision and publication event. Correction/retraction preserve prior versions and notice. Emergency unpublish requires dedicated capability, reason, durable audit and mandatory post-review. Exact permission separation remains ADR-010/policy work.

### 3.7 Import & Data Quality — ingest

| Aggregate kind | Состояния | Допустимые переходы | Полномочие и guards |
|---|---|---|---|
| import_job | Received, Quarantined, Inspecting, Validating, Staged, PreviewReady, AwaitingApproval, Applying, Applied, Reported, Rejected, FailedRetryable, FailedTerminal, Cancelled, NeedsReconciliation | receive ∅→Received; quarantine→Quarantined; inspect→Inspecting; validate→Validating; stage→Staged; preview→PreviewReady; request_approval→AwaitingApproval; apply→Applying; applied→Applied; report→Reported; cancel/reject only before Applying; retry resumes same job/operation from last confirmed checkpoint; partial/uncertain apply→NeedsReconciliation; resume after reconciliation; terminal failure→FailedTerminal | ingest.archive.receive/inspect/validate/stage/approve_apply/reconcile/cancel; G-AUTH/G-QUARANTINE/G-SNAPSHOT/G-VERSION/G-IDEMP; exact approval/fingerprint; stable owner idempotency keys; owner-local durable receipts; no cross-module writes; final Reported gate. |
| quarantine_object | Quarantined, Inspecting, Cleared, Rejected, Expired | receive ∅→Quarantined; inspect→Inspecting; clear→Cleared; reject→Rejected; expire Quarantined/Inspecting/Cleared→Expired under approved policy | ingest.archive.inspect; G-AUTH/G-QUARANTINE/G-POLICY; path traversal, symlink escape, special files, MIME/size/decompression checks; no scanner does not mean Cleared. |
| staging_record | Staged, Validated, Conflict, Approved, Applying, Applied, Skipped, Failed, ReconciliationRequired | create ∅→Staged; validate→Validated; conflict→Conflict; resolve Conflict→Validated or Skipped; approve→Approved; apply→Applying; confirmed owner receipt→Applied/Skipped; uncertain effect→ReconciliationRequired; confirmed no-effect→same-key retry | ingest.stage/approve_apply/reconcile; G-AUTH/G-SNAPSHOT/G-REF/G-IDEMP; matching owner receipt required to resolve; unknown/mismatched receipt stays unresolved; no manual Applied override; no direct writes. |
| import_preview | Building, Ready, Invalidated, Superseded | build ∅→Building; ready→Ready; invalidate Ready→Invalidated; supersede Ready/Invalidated→Superseded | ingest.validate/stage; G-OWNER/G-SNAPSHOT/G-VERSION; immutable fingerprint, staging snapshot, counts and warnings; mutation invalidates approval. |
| import_approval | Pending, Approved, Revoked, Expired, Consumed | request ∅→Pending; approve→Approved; revoke Approved→Revoked; expire Pending/Approved→Expired; consume Approved→Consumed | ingest.approve_apply; G-AUTH/G-SOD/G-SNAPSHOT/G-POLICY; approver authorized and distinct from uploader where policy requires; exact preview checksum; one-time consumption. |
| data_quality_issue | Open, Triaged, RemediationPlanned, Resolved, AcceptedRisk, Reopened | detect ∅→Open; triage→Triaged; plan→RemediationPlanned; resolve Triaged/RemediationPlanned→Resolved; accept_risk→AcceptedRisk; reopen Resolved/AcceptedRisk→Reopened | ingest.reconcile; G-AUTH/G-REF/G-VERSION; evidence/severity rationale; AcceptedRisk requires designated approver and review policy. |

**Инварианты:** partial apply never becomes Applied/Reported until reconciliation accounts for all owner operations. Retry only unconfirmed idempotent operations with the original key. Cancel/reject only before Applying. Owner-local receipts are authoritative; no global rollback or autonomous publication. Reported requires complete final accounting.

### 3.8 Search & Discovery — search

| Aggregate kind | Состояния | Допустимые переходы | Полномочие и guards |
|---|---|---|---|
| indexing_job | Queued, Running, Completed, CompletedWithErrors, FailedRetryable, FailedTerminal, Cancelled, Superseded | enqueue ∅→Queued; start Queued/FailedRetryable→Running; complete→Completed; partial→CompletedWithErrors; retry CompletedWithErrors/FailedRetryable→Queued; retryable_failure→FailedRetryable; terminal_failure→FailedTerminal; cancel Queued/Running→Cancelled; supersede Queued/Running→Superseded | search.index.run/retry; G-AUTH/G-VERSION/G-IDEMP; same job and pinned source/config/visibility/ACL watermarks; retry only unconfirmed work; stale/out-of-order updates cannot overwrite newer index version. |
| search_config_version | Draft, Validated, Active, Superseded, Rejected | create ∅→Draft; validate→Validated; activate→Active; supersede Active→Superseded; reject Draft/Validated→Rejected | search.config.manage; G-AUTH/G-SOD/G-VERSION; immutable activated version; rollback is a new activation, not history rewrite. |

**Инварианты:** index disposable/rebuildable and noncanonical. Unpublish, retire, permission revocation or visibility uncertainty triggers fail-closed invalidation. Consistency SLA and retry limits remain Open.

### 3.9 Learning — learning

| Aggregate kind | Состояния | Допустимые переходы | Полномочие и guards |
|---|---|---|---|
| learning_path | Draft, Validated, Published, Suspended, Superseded, Retired | create ∅→Draft; validate→Validated; publish→Published; suspend Published→Suspended; reinstate Suspended→Published; supersede Published/Suspended→Superseded; retire Draft/Validated/Suspended/Superseded→Retired | learning.path.create/edit/publish; G-AUTH/G-REF/G-SNAPSHOT/G-VERSION/G-POLICY; exact path version gates all steps; no automatic step-state cascade; source visibility/editorial eligibility checked; published version immutable. |
| learning_step | Draft, Validated, Active, Suspended, Superseded, Removed | create ∅→Draft; validate→Validated; activate→Active; suspend Active→Suspended; reinstate Suspended→Active; supersede Active/Suspended→Superseded; remove Draft/Validated/Superseded→Removed | learning.path.edit; G-AUTH/G-REF/G-VERSION; belongs to exact path version; ordering/prerequisites valid; target eligible; history preserved. |

**Append-only progress:** learning_progress_event immutable; current progress is user-scoped projection. Record requires learner scope. Hidden content cannot leak through progress metadata. Retention/erasure remains gated by LDM-OPEN-011.

### 3.10 AI Assistance — ai

| Aggregate kind | Состояния | Допустимые переходы | Полномочие и guards |
|---|---|---|---|
| ai_scenario | Draft, Validated, Active, Suspended, Retired | create ∅→Draft; validate→Validated; activate→Active; suspend Active→Suspended; reinstate Suspended→Active; retire Draft/Validated/Suspended→Retired | ai.scenario.manage; G-AUTH/G-SOD/G-POLICY/G-VERSION; provider/scenario/data-class allowlist; external transfer disabled by default; policy/tool/prompt versions pinned. |
| ai_job | Queued, ContextRetrieval, AwaitingProvider, Running, Validating, Completed, FailedRetryable, FailedTerminal, Cancelled, Denied | enqueue ∅→Queued; retrieve Queued→ContextRetrieval; invoke ContextRetrieval→AwaitingProvider; provider_started AwaitingProvider→Running; validate Running→Validating; complete Validating→Completed; retryable_failure ContextRetrieval/AwaitingProvider/Running/Validating→FailedRetryable; terminal_failure ContextRetrieval/AwaitingProvider/Running/Validating/FailedRetryable→FailedTerminal; retry FailedRetryable→Queued; cancel Queued/ContextRetrieval/AwaitingProvider/Running→Cancelled; deny Queued/ContextRetrieval/AwaitingProvider→Denied | ai.job.run; G-AUTH/G-REF/G-SNAPSHOT/G-POLICY/G-IDEMP; allowlisted provider/data class; invocation outcomes independently tracked; same-key retry only with confirmed safe evidence and fresh authorization/context; unknown outcome reconciled; no canonical write. |
| ai_suggestion | Proposed, Validated, AwaitingHumanDecision, Accepted, Rejected, Expired, Superseded | create ∅→Proposed; validate→Validated; request_decision→AwaitingHumanDecision; accept/reject→Accepted/Rejected; expire from nonterminal→Expired; supersede from nonterminal→Superseded | ai.suggestion.decide; G-AUTH/G-SNAPSHOT/G-POLICY/G-VERSION; diff/provenance visible; acceptance re-resolves and reauthorizes target and calls owner command; acceptance is not proof of target mutation. |

**Инварианты:** AI output untrusted. Job completion and suggestion acceptance are distinct. Accepted suggestion cannot autonomously merge, decide editorially or publish. New decision after rejection/expiry requires a new suggestion.

### 3.11 Public Experience — public_view

| Aggregate kind | Состояния | Допустимые переходы | Полномочие и guards |
|---|---|---|---|
| public_page_projection | Pending, Building, Ready, Stale, Invalidated, Failed | request_build ∅→Pending; start→Building; complete→Ready; source_changed Ready→Stale; invalidate any nonterminal→Invalidated; fail Building→Failed | public.projection.build; G-OWNER/G-REF/G-SNAPSHOT/G-POLICY/G-VERSION; only published/visible source; source revision and policy watermark pinned; no serving while restrictive change is uncertain. |
| public_route_alias | PendingReview, Active, Redirected, Disabled, Rejected | propose ∅→PendingReview; approve→Active; redirect Active→Redirected; disable Active/Redirected→Disabled; reject PendingReview→Rejected; reactivate Disabled→Active only after fresh validation | public.route.manage; G-AUTH/G-REF/G-POLICY/G-VERSION; Redirected and Rejected terminal; Disabled reactivation requires route uniqueness, target publication, visibility and redirect-loop checks; distinct from Knowledge alias. |
| sitemap_entry | Pending, Included, Excluded, Stale, Invalidated | enqueue ∅→Pending; include→Included; exclude Pending/Included→Excluded; source_changed Included→Stale; invalidate any nonterminal→Invalidated | public.projection.build; G-OWNER/G-POLICY/G-VERSION; public-eligible routes only; derived/rebuildable. |

**Инварианты:** Public Experience owns projections, not canonical content/entity/relation data. URL refresh/back-forward cannot weaken visibility. Invalidation is fail-closed.

### 3.12 Administration & Audit — admin

| Aggregate kind | Состояния | Допустимые переходы | Полномочие и guards |
|---|---|---|---|
| governance_request | Draft, Submitted, UnderReview, Approved, Rejected, Withdrawn, Executed, Failed, NeedsReconciliation | create ∅→Draft; submit Draft→Submitted; review Submitted→UnderReview; approve/reject UnderReview→Approved/Rejected; withdraw Draft/Submitted→Withdrawn; owner_receipt Approved→Executed; terminal_owner_failure Approved→Failed; unknown_outcome Approved→NeedsReconciliation; matching_receipt NeedsReconciliation→Executed; confirmed_no_effect NeedsReconciliation→Approved for same-key retry | admin.governance.request/review; G-AUTH/G-SOD/G-SNAPSHOT/G-VERSION/G-IDEMP; domain owner receipt is authoritative; unknown/mismatched result remains NeedsReconciliation; safe retry preserves idempotency key; Admin stores request/receipt only, no direct taxonomy/domain writes. |
| admin_setting | Draft, Active, Superseded, Disabled | propose ∅→Draft; activate→Active; supersede Active→Superseded; disable Draft/Active/Superseded→Disabled | admin.settings.manage; G-AUTH/G-SOD/G-VERSION; allowlisted non-domain settings only; secrets remain in secret provider; safe fingerprints/reason recorded. |

**Append-only audit:** audit_event has no update/delete lifecycle. Creation records actor, action, target, timestamp, outcome and correlation/reason as applicable. Correction appends a new event. Audit query is permission-gated and itself audited; durable sink failure semantics remain EVT-OPEN-004.

## 4. Cross-module transition invariants

| Triggering owner transition | Consumer behavior | Completion condition |
|---|---|---|
| IAM revoke/policy change/session revoke/account suspend | Protected consumers synchronously re-check authorization; async projections invalidate/deindex | Authorization boundary denies subsequent requests; event delivery is not the security boundary. |
| Knowledge merge | Each registered consumer/reference family records owner-local disposition; historical refs remain pinned | NeedsReconciliation until G-CONSUMER passes. |
| Knowledge retire | Consumers re-evaluate eligibility; no physical deletion or blind rewrite | Mandatory consumer outcomes per approved registry. |
| Content revision freeze | Editorial/AI/import pin exact revision/checksum | Freeze only after immutable snapshot token exists. |
| Editorial publish/unpublish/retract | Search/Public/Graph/Learning invalidate or rebuild; visibility fail-closed | Public Ready only from committed publication and current visibility. |
| Import partial apply | Orchestrator records per-owner receipts; retry only unconfirmed idempotent commands | Reported only after reconciliation and accounting. |
| Science assessment/method supersede | Consumers retain method/source/version snapshot | Historical assessments remain reproducible. |
| Relation type deprecate/retire | Existing relations retain pinned type version | No silent semantic rewrite. |
| Learning path publish/suspend | Public/Search project only eligible published path version | Progress remains private/user-scoped. |
| AI suggestion accepted | AI records human decision; target owner independently validates and executes | Acceptance is not target mutation success. |
| Public projection invalidated | Public/cache/sitemap fail closed and rebuild | No stale private content served. |
| Governance request executed | Domain owner command is authoritative; Admin records receipt | No admin-side direct domain write. |

## 5. Provenance and versioning applicability

| Aggregate/fact class | Transition history | Version/snapshot | Reason/decision | Provenance |
|---|---|---|---|---|
| IAM account/grant/policy/session | Required | Aggregate version; policy watermark where required | Required for suspend/revoke/deactivate/exception | Actor, scope, policy version; never secrets |
| Knowledge entity/alias/identifier/duplicate | Required | Entity/registry version; duplicate comparison snapshot | Required for resolve/reject/retire/protect | Identity source/evidence |
| Merge/retire | Required | Source/target versions, impact manifest and registry version | Always required | Decision, reason, actor, consumer receipts |
| Content/revision/assets/localization | Required | Revision snapshot/checksum; scan/rights evidence | Required for rights rejection/revocation and terminal transitions | Author/source/rights/scan as applicable |
| Science records/methods | Required for lifecycle; facts append-only | Record/method/source versions and assessment snapshot | Required for assessment/supersession/withdrawal | Citation/source/locator/method/rationale |
| Graph taxonomy/relation | Required | Relation/type version and endpoint snapshot | Required for challenge/retire/exception | Rationale and supporting evidence |
| Editorial workflow | Required | Submission snapshot and exact content revision | Always for decision/publish/correct/retract/appeal | Review, COI, rationale, decision, actor |
| Import pipeline | Required | Archive fingerprint, manifest, staging/preview checksum | Required for approval/reject/conflict/reconcile | Source, validation and per-owner receipts |
| Search config/job | Required | Source/config version and ACL watermark | Required for cancel/override/failure resolution | Job attempts and source event refs |
| Learning path/step | Required | Immutable path version and linked source versions | Required for publish/suspend/retire | Curator, source refs and visibility checks |
| AI scenario/job/suggestion | Required | Scenario/policy/model/prompt/tool/context manifest | Required for deny/accept/reject/override | Minimized retrieval manifest and human decision |
| Public projections/routes | Required | Source revision/policy watermark/projection version | Required for route override/disable | Owner refs and build manifest |
| Governance/settings/audit | Required for workflow/settings; audit append-only | Policy/config version and safe checksum | Required for approval/denial/exception | Request, decision, actor, outcome |

No retention duration, personal-data erasure workflow, legal hold policy or privacy exception is introduced. LDM-OPEN-011 remains Deferred; personal-data lifecycle implementation requires approved privacy/legal policy.

## 6. Replay, reversibility and terminality

| Transition class | Replay rule | Reversibility |
|---|---|---|
| Create/register | Same operation_id returns same result; duplicate semantic identity is domain conflict | No delete; compensate by retire/withdraw where allowed |
| Activate/validate/freeze | Exact replay is no-op success; changed payload conflicts | Freeze immutable; reopen only as new revision/branch |
| Grant/revoke/session | Exact replay returns prior outcome | Regrant/reissue is a new grant/credential/session |
| Merge/retire/retract | Exact replay returns same operation; no blind retry after partial effects | No direct unmerge/unretire/unretract; compensating operation/new decision |
| Publish/unpublish | Exact replay returns same publication event; exact snapshot required | Republish requires new authorized action; retraction terminal |
| Import apply | Per-owner idempotency; retry unconfirmed steps only | No global rollback; reconcile/compensate per owner |
| Index/projection build | Idempotent for same source/config/policy version | Derived output can be rebuilt; canonical source unchanged |
| Append-only fact | Duplicate key rejected or exact replay acknowledged | Never edit/delete; correction appends superseding fact |

Terminality is aggregate-specific, not a universal enum. Any transition not explicitly listed is forbidden. States such as Rejected, Withdrawn, Revoked, Expired, Retired, Merged, Retracted, Removed and Completed are terminal only where the aggregate row says so.

## 7. Required contract tests

For each aggregate kind and transition, future implementation tests must verify:

1. Legal transition succeeds from exact state/version; every unlisted transition is rejected.
2. Missing/insufficient permission is denied; scope and deny precedence enforced.
3. Separation-of-duties and COI violations denied.
4. Missing reason, decision or snapshot rejected where required.
5. Stale expected_version fails without mutation.
6. Exact operation_id/payload replay creates one effect/transition/event.
7. Same operation_id with different payload is an idempotency conflict.
8. Current state, version, transition history and outbox commit atomically in owner module.
9. Outbox failure rolls back owner command; consumer inbox marker and local effect are atomic.
10. Typed refs resolve to allowed kind and eligible target; unresolved/ambiguous/unauthorized refs fail closed.
11. Terminal-state transitions rejected except explicit compensating command.
12. Consumer handles duplicate, out-of-order, stale and version-gap events idempotently.
13. Historical snapshots/facts unchanged after correction, merge, retire, unpublish or policy change.
14. Sensitive data absent from transition/event/audit payloads unless separately approved.
15. Architecture tests prove no cross-module persistence writes.

Это acceptance criteria будущих тестов; тесты данным документом не объявляются выполненными.

## 8. Open decisions

| ID | Open item | Consequence |
|---|---|---|
| LSM-OPEN-001 | Exact IAM capability keys, role/scope/delegation and emergency/MFA policy (ADR-010) | Permission labels remain logical candidates. |
| LSM-OPEN-002 | Confirm every aggregate state vocabulary against full physical dictionary and domain workflows | Candidate states may require narrowing/splitting. |
| LSM-OPEN-003 | Exact event names/schemas and producer-consumer edges; EVT-OPEN-001..008 | Transition-to-event mapping provisional. |
| LSM-OPEN-004 | Typed-reference allowlists and target eligibility; TR-OPEN-001..008 | Owner decisions accepted at design level in Typed Reference Registry §11; resolver implementation and contract evidence remain open. |
| LSM-OPEN-005 | Privacy/legal retention, erasure and legal hold; LDM-OPEN-011 | No retention/erasure semantics may be inferred. |
| LSM-OPEN-006 | Aggregate-specific terminality, retry limits and operational thresholds | Requires owner review and workload evidence. |
| LSM-OPEN-007 | Canonical lifecycle vs editorial visibility vs projection state | Field-level separation review required. |
| LSM-OPEN-008 | Owner resolver contracts and mandatory merge/retire consumer families | Knowledge Core completion gate remains partial. |
| LSM-OPEN-009 | Durable audit failure behavior and event transport/replay | EVT-OPEN-004/008 remain open. |
| LSM-OPEN-010 | Per-aggregate reason-code catalog, error taxonomy and transition-code registry versioning | Required for implementation and stable event contracts. |

## 9. Audit disposition

Матрица расширяет PM-AUD-005 от table-level coverage до candidate aggregate-specific lifecycle contracts по 12/12 модулям. Это documentary design only; не доказательство DB constraints, transaction behavior, resolver correctness, permission enforcement, event delivery или runtime behavior.

**PM-AUD-005: Partially Addressed — candidate aggregate/state/transition coverage drafted; owner review, contract crosswalk, exact permissions, typed/event contracts, privacy/legal gate and implementation evidence remain. Общий физический аудит остаётся NOT PASSED.**

SQL, DDL, migrations и production code не создавались и не разрешаются данным документом. Приёмка физической модели не запрашивается.


## 10. Cross-document reconciliation checkpoint — 2026-12-18

Detailed aggregate crosswalk and future contract-test design are maintained in [PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md](PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md) 0.4.0. The crosswalk verifies 50/50 aggregate kinds against PDM §21.1 and records 25 explicit semantic/field/workflow findings (LSM-XW-001..025).

The matrix remains a candidate baseline. Do not infer missing states or transitions from broad module commands. Where dictionary/workflow evidence is incomplete or contradictory, retain the finding and prohibit executable contract-test generation for that unresolved edge until an owner/module contract decision is recorded. Current high-impact examples include credential rotation, media scan-vs-rights state, editorial appeal outcomes and return-to-author, import reconciliation retries, AI job edges and public projection requeue. IAM-01 and IAM-02 grant/policy field semantics are addressed at design level, but IAM capability matrix, policy retirement effect and synchronous event boundary remain open; service_principal is explicitly excluded pending IAM-owned registry.

Future test-suite IDs and aggregate coverage are in the crosswalk document. They are acceptance criteria for future implementation, not executed tests. ADR-010, EVT-OPEN-001..008 and LDM-OPEN-011 remain open/deferred. TR-OPEN-001..008 owner decisions are accepted at design level; resolver implementation/evidence remain open. Overall physical audit remains NOT PASSED.


## 11. IAM-03 owner-accepted lifecycle refinement — 2026-12-18

IAM_CREDENTIAL_ROTATION_MODEL.md 0.2.0 records owner acceptance of IAM-03-OPEN-01..05. The existing credential state vocabulary remains `PendingVerification, Active, Expired, Revoked, Compromised`; the accepted edges and guards are:

| Aggregate | Accepted transition / invariant |
|---|---|
| Old `credential_reference` | Only an exact credential already in `Compromised` enters `Revoked` through `revoke_compromised`. Compromised is rejected for authentication immediately; it can never return to Active. |
| New `credential_reference` | A distinct new aggregate is registered as `PendingVerification`; this state cannot authenticate. Valid proof-of-control permits `PendingVerification → Active`. A transient verification failure leaves the state unchanged. Definitive provider/proof failure or challenge expiry permits `PendingVerification → Revoked` with reason code. Retry requires a new aggregate. |
| Paired rotation | Old and new transitions remain separate aggregate facts, committed in one local IAM transaction after external secret provisioning and correlated by the same `operation_id` and `correlation_id`. No distributed transaction. |
| `user_session` | Confirmed compromise causes revocation of every Active session belonging to the affected user. Protected requests enforce revocation synchronously at the IAM boundary. No session-to-credential linkage is inferred. |

Multiple Active credentials of the same kind are allowed; commands target exact credential IDs and do not mutate sibling credentials. Secret material remains prohibited from persistence/history/audit/log/event snapshots. No new lifecycle state, aggregate kind, table, field or event is introduced by this owner decision. These are accepted design rules, not executed DB/runtime tests.


## 11. LSM-XW-005 — owner-accepted Knowledge identity adjunct contracts (2026-12-18)

| Aggregate | States | Allowed transitions | Guards / terminality |
|---|---|---|---|
| entity_alias | PendingReview, Active, Rejected, Retired | propose ∅→PendingReview; approve PendingReview→Active; reject PendingReview→Rejected; retire Active→Retired | Knowledge Core authorization, expected version, idempotency; namespace-specific deterministic versioned normalization; Active unique by namespace+normalized_value+locale; collision fails closed; Rejected/Retired terminal; new proposal gets new ID. Alias is not public route alias. |
| external_identifier | PendingVerification, Active, Rejected, Revoked | register ∅→PendingVerification; verify PendingVerification→Active; reject PendingVerification→Rejected; revoke Active→Revoked | Evidence/provider authority required to activate; uniqueness across PendingVerification and Active only within documented provider uniqueness scope; ambiguous non-unique resolution fails closed; no implicit merge; Rejected/Revoked terminal; retry creates new ID. |
| duplicate_candidate | Open, UnderReview, Confirmed, Dismissed, Superseded | detect ∅→Open; begin_review Open→UnderReview; confirm UnderReview→Confirmed; dismiss Open/UnderReview→Dismissed; supersede Open/UnderReview→Superseded | Distinct endpoints; canonical unordered pair; one non-terminal candidate per pair; compared entity versions and evidence snapshot pinned; Confirmed is not merge authorization; Confirmed/Dismissed/Superseded terminal; reassessment creates new candidate, optionally linked as successor. |

Future suite updates: CT-KNOW-02 (alias lifecycle, normalization, collision and target eligibility); CT-KNOW-03 (external identifier proof, provider-scoped uniqueness races and ambiguous resolution); CT-KNOW-04 (duplicate pair canonicalization, active-pair uniqueness, pinned evidence/version, terminality and no implicit merge). Cross-cutting suites must include stale-version, authorization, idempotency/replay, provenance, concurrency and fail-closed resolver behavior. These are test criteria only; no tests executed.



## 12. LSM-XW-006 — owner-accepted merge/retire operation contract (2026-12-18)

### 12.1 Operation state registry

| Aggregate | States | Legal transitions | Guards / terminality |
|---|---|---|---|
| merge_operation | Proposed, Approved, Applying, NeedsReconciliation, Completed, Rejected, Cancelled, Failed | create ∅→Proposed; approve Proposed→Approved; begin Approved→Applying; partial/uncertain outcome Applying→NeedsReconciliation; resume NeedsReconciliation→Applying; complete Applying→Completed or NeedsReconciliation→Completed only after all completion gates pass; reject Proposed→Rejected; cancel Proposed/Approved→Cancelled only before any consumer effect; fail Applying/NeedsReconciliation→Failed only after controlled reconciliation proves terminal unrecoverability | Knowledge Core owns operation; authorize, source/target expected versions, same node type by default, source≠target, canonical Active target, no cycle, immutable impact manifest and registry version, G-IDEMP/G-OWNER/G-VERSION/G-POLICY/G-SNAPSHOT. Failed/Completed/Rejected/Cancelled terminal. No direct unmerge; post-terminal correction is a compensating operation. |
| retire_operation | Proposed, Approved, Applying, NeedsReconciliation, Completed, Rejected, Cancelled, Failed | create ∅→Proposed; approve Proposed→Approved; begin Approved→Applying; partial/uncertain outcome Applying→NeedsReconciliation; resume NeedsReconciliation→Applying; complete Applying→Completed or NeedsReconciliation→Completed only after all completion gates pass; reject Proposed→Rejected; cancel Proposed/Approved→Cancelled only before any consumer effect; fail Applying/NeedsReconciliation→Failed only after controlled reconciliation proves terminal unrecoverability | Knowledge Core owns operation; authorization, expected entity version, reason, impact manifest/registry version, policy/protection/legal-hold checks, mandatory owner receipts. Applying/NeedsReconciliation derives mutation lock while entity remains Active. Completion atomically sets entity Retired + retired_at. Failed/Completed/Rejected/Cancelled terminal. No direct restore; post-terminal correction is a compensating operation. |

**Transition interpretation:** NeedsReconciliation is the sole recoverable partial/uncertain state. A transient error, timeout, unavailable consumer, missing acknowledgement or unknown commit outcome MUST NOT transition directly to Failed. Recovery queries/replays owner-local receipts and retries only missing or explicitly retryable effects. Failed is allowed only after reconciliation establishes a terminally unrecoverable result with recorded evidence and reason. There is no Failed→Applying edge.

### 12.2 Owner-local durable receipts — no new receipt table

Every mandatory consumer/reference family in the immutable impact manifest returns a durable receipt from its owning module. The receipt records (as a logical contract): operation identity, consumer module, reference family, pinned registry/contract version, stable acknowledgement operation identity, explicit disposition, resulting local aggregate version where applicable, recorded time and safe failure code. Consumer owns its receipt and local effect. It uses existing owner-local reconciliation/inbox/aggregate-history mechanisms; no dedicated retire receipt table, shared receipt table or global receipt store is introduced.

Allowed dispositions: Preserved, RetargetedInNewVersion, ReviewRequired, Invalidated, NotApplicableApproved. ReviewRequired must create/link a separately tracked review obligation with accountable owner and auditable status. NotApplicableApproved requires explicit authorized policy/decision evidence. Blocked, Failed, absent, stale or ambiguous receipts are nonterminal and cannot satisfy completion.

For merge, merge_consumer_status remains Knowledge Core orchestration metadata and summarizes receipts per merge operation + consumer + reference family; it is not the authoritative consumer receipt. For retire, no separate consumer-status table is created. Knowledge Core obtains and validates owner-local receipts through the consumer contract against the pinned impact manifest. Exact physical placement/field mapping is a separate reconciliation item; this decision does not silently add fields.

### 12.3 Completion gates

- Merge: Knowledge Core commit of source Active→Merged + entity_resolution activation is atomic; every mandatory consumer family has a durable valid terminal disposition or explicit owner-approved exception; no unresolved stale-version, authorization, policy or reconciliation conflict. ReviewRequired remains a separately tracked obligation, not a disguised retarget.
- Retire: no effective protection or independent blocking hold; every mandatory consumer family has a durable valid terminal disposition or explicit owner-approved exception; no unresolved reconciliation; one Knowledge Core local transaction atomically completes retire_operation, changes entity Active→Retired, sets retired_at and appends transition/version/provenance plus applicable producer outbox record.
- A mandatory consumer omitted from the pinned impact manifest is not silently ignored; manifest completeness/registry version must be validated against the approved registry before Applying.

### 12.4 Idempotency, retry, cancellation and compensation

- Same operation_id + same canonical request payload is idempotent; return the existing operation without duplicate mutation, transition, version, receipt or event. Same operation_id + different payload is rejected.
- Each consumer acknowledgement has its own stable idempotency identity. Duplicate delivery returns the existing receipt and does not repeat the local effect.
- Producer mutation + transition/version + outbox insert are one local transaction. Consumer inbox marker + local effect + receipt are one local transaction. Delivery is at-least-once; no distributed transaction or exactly-once claim.
- Retry is only from NeedsReconciliation to Applying, after checking pinned manifest/registry version, current owner aggregate versions, authorization and existing receipts. Only missing or explicitly retryable effects are processed. Changed scope/manifest is not silently substituted.
- Cancel only Proposed/Approved and only before any consumer effect may have committed. Otherwise reject cancellation and reconcile.
- Failed is terminal. If terminal failure is proven after reconciliation, record safe reason/evidence and stop automatic retry. Correction after Failed or Completed is a new separately authorized compensating operation; original history/receipts are immutable.

### 12.5 Future test suites

CT-KNOW-05 (merge_operation) verifies every legal/illegal edge; operation ID replay and payload conflict; pinned manifest and registry; mandatory family enumeration; all five dispositions; ReviewRequired follow-up tracking; NotApplicableApproved authorization; stale/missing/ambiguous receipt blocking; partial effect → NeedsReconciliation; receipt-aware resume; no Failed→Applying; terminal compensation semantics; atomic source merge/resolution and outbox boundary.

CT-KNOW-06 (retire_operation) verifies the same operation/idempotency/recovery rules; no dedicated receipt table; owner-local receipt retrieval for every mandatory consumer family; hold/protection denial; operation-derived lock; cancellation only pre-effect; completion atomicity of Retired + retired_at + operation + transition/version/outbox; Failed terminal and compensation-only recovery.

CT-KNOW-07 (merge_consumer_status) verifies it is Knowledge Core orchestration metadata only; uniqueness by merge operation/module/reference family; exact registry pin; status/disposition separation; only valid terminal dispositions satisfy merge gate; Blocked/Failed remain nonterminal; acknowledgement replay idempotency; no consumer-owned writes; stale version and duplicate receipt handling.

All suites are future contract tests only. No runtime tests have been executed.



## 13. LSM-XW-007 — orthogonal media asset state machines (2026-12-18)

### 13.1 Scan assessment state machine

| States | Legal transitions | Guards |
|---|---|---|
| Pending, Scanning, Passed, Failed, Error, Stale | receipt ∅→Pending; start Pending/Error/Stale→Scanning; conclude Scanning→Passed/Failed/Error; invalidate Passed/Failed/Error→Stale when bytes or applicable scan policy no longer match | Result is bound to exact checksum + scanner/policy version and immutable. New attempt/version, not overwrite, for reassessment. Only current Passed clears the safety gate. Missing scanner/timeout is Error or Pending, never Passed. |

Failed is conclusive unsafe result for assessed bytes; Stale means assessment no longer applies; Error means no conclusive result. Historical result remains immutable; new attempt creates a new assessment version/identity.

### 13.2 Rights decision state machine

| States | Legal transitions | Guards |
|---|---|---|
| Unknown, PendingReview, Granted, Restricted, Denied, Revoked, Expired | initialize→Unknown; Unknown→PendingReview; PendingReview→Granted/Restricted/Denied; Granted↔Restricted only via new evidenced decision version; Granted/Restricted→Revoked/Expired; Denied/Revoked/Expired terminal for that decision version | Decision includes evidence/provenance, authority, applicable scope, validity interval when defined, policy/contract version. Reconsideration creates a new decision version; no historical rewrite. Rights are independent of scan. |

### 13.3 Asset lifecycle

| States | Legal transitions | Guards |
|---|---|---|
| Active, Retired | create/ingest→Active; retire Active→Retired | Retired terminal for asset identity; re-ingest creates a new identity. Quarantine is handling condition, not lifecycle state. |

### 13.4 Derived contextual availability (not a lifecycle state machine)

For each typed use_context, derive Available, Restricted, Pending or Unavailable. It is not directly writable and does not transition independently; recompute on dependency change. Precedence: hard deny/hold→Unavailable; else unresolved required input→Pending; else conditional permission→Restricted; else Available. Hard deny overrides Pending. Inputs: current checksum-bound scan result, current rights decision and its scope, asset lifecycle, storage retrievability/integrity, applicable holds, requesting usage role/context and policy version. Purpose is mandatory; other dimensions apply only when required by the rights instrument. Restricted requires enforceable conditions and caller eligibility; otherwise Unavailable. No context-free/global availability assertion is valid.

### 13.5 Reference lifecycle and serving rules

content_asset_reference: Pending→Active after exact usage-role/context validation; Active→Invalidated on explicit owner workflow or a relevant dependency/policy change that invalidates the binding; Pending/Active/Invalidated→Removed under authorized history-preserving removal. A rights/scan change does not silently rewrite reference history or cascade all references to a single state. Serving/rendering/publication re-evaluates contextual availability and fails closed. Invalidation of derived projections is handled by their owning modules.

### 13.6 Future contract tests

CT-CONT-03 verifies independent scan/rights/lifecycle dimensions, exact transitions, checksum/policy binding, immutable scan and rights evidence, fail-closed behavior, contextual policy evaluation, precedence, restriction enforcement, cache isolation/invalidation, rights revocation, threat/scan invalidation, storage loss, and no global persisted availability.

CT-CONT-04 verifies reference activation against actual usage role/context; active-reference serving re-evaluation; no implicit rights/scan cascade; explicit invalidation provenance; frozen revision history preservation; projection invalidation/rebuild ownership; and fail-closed publication/render behavior.

## 14. P-01 owner-approved state machines — LSM-XW-008..010 (2026-12-18)

**Normative precedence:** this owner-approved section supersedes conflicting earlier candidate rows in §3.2 (content_item/content_revision), §3.4 (Argument/Evidence/Source Profile) and §3.5 (relation taxonomy) for LSM-XW-008..010. Earlier rows remain historical design context only; implementation must use §14.

| Aggregate | States | Legal transitions / guards |
|---|---|---|
| content_item | Draft, Active, Retired | create→Draft; activate Draft→Active; retire Draft/Active→Retired. Retired terminal; no new work; Editorial handles existing publication. |
| content_revision | Draft, Validated, Frozen, Superseded, Withdrawn | create→Draft; validate Draft→Validated; freeze Draft/Validated→Frozen; supersede Frozen→Superseded; authorized withdraw Draft/Validated/Frozen→Withdrawn. Frozen immutable/no thaw; correction=new ID; one active line per content+locale; stale edit rejected. |
| argument_record | Draft, Complete, Superseded, Withdrawn | create→Draft; complete Draft→Complete; supersede Draft/Complete→Superseded; withdraw Draft/Complete→Withdrawn. Complete requires Premise+Conclusion; structural only. |
| evidence_record | Draft, Validated, Superseded, Withdrawn | create→Draft; validate Draft→Validated; supersede Draft/Validated→Superseded; withdraw Draft/Validated→Withdrawn. Validated is not truth; assessment separate. |
| evidence_claim_association | Proposed, Active, Challenged, Superseded, Withdrawn | propose→Proposed; activate; challenge Active→Challenged; resolve→Active or Superseded; supersede/withdraw explicit. Pins endpoint versions; no implicit cascade. |
| source_profile | Draft, Verified, Superseded, Withdrawn | create→Draft; verify Draft→Verified; supersede Verified→Superseded; withdraw Draft/Verified→Withdrawn. Verified means identity/provenance only. |
| relation_group/type | Draft, Active, Deprecated, Retired | create→Draft; activate; deprecate Active→Deprecated; retire Draft/Deprecated→Retired. Fixed eight groups; new relations require Active group/type. |
| relation | Existing §3.5 states/edges | Retain existing allowlist; exact endpoints and type/group versions pinned; migration is explicit audited revision. |

Freeze requires immutable token bound to revision/version/checksum/locale/reference manifest before commit. Consumers pin exact token. Scientific lifecycle, assessments, consensus and Editorial publication are independent. Deprecation/retirement prevents new relation use but does not rewrite existing relations. Graph owns taxonomy; delegated Admin cannot write it.

### 14.1 Future contract tests — specified, not executed
- CT-CONT-05 freeze immutability/token binding/idempotency/no thaw/new revision correction.
- CT-CONT-06 single working line and stale concurrent edit rejection.
- CT-CONT-07 item retirement vs Editorial publication ownership and fail-closed projections.
- CT-CONT-08 exact snapshot pinning by Editorial/AI/Import; no latest substitution.
- CT-SCI-01 Argument structural completeness only.
- CT-SCI-02 Evidence validation vs immutable method-versioned assessment.
- CT-SCI-03 independent Evidence–Claim lifecycle, endpoint pinning and no cascade.
- CT-SCI-04 Source Verified identity-only; no trust score.
- CT-SCI-05 scientific and editorial dimension separation.
- CT-GRAPH-01 fixed eight-group governance.
- CT-GRAPH-02 immutable relation type version pinning.
- CT-GRAPH-03 deprecation/retirement no mass transition.
- CT-GRAPH-04 explicit audited relation migration with endpoint validation.
No tests, runtime/database/renderer/concurrency evidence executed.



## 16. P-02 — Editorial Workflow owner-approved lifecycle contracts (2026-12-18)

**Normative precedence:** this section supersedes the earlier candidate Editorial rows in §3.6 for LSM-XW-011..013. State codes below are canonical machine values; human display labels are presentation-only.

| Aggregate kind | Canonical states | Legal transitions | Guards / terminality |
|---|---|---|---|
| submission | Draft, Submitted, InTriage, InReview, ChangesRequested, Resubmitted, Approved, Scheduled, Published, Corrected, Retracted, Rejected, Withdrawn, Unpublished | create→Draft; submit Draft→Submitted; triage Submitted/Resubmitted→InTriage; start_review InTriage→InReview; request_changes InTriage/InReview→ChangesRequested; resubmit ChangesRequested→Resubmitted; approve InReview→Approved; reject InTriage/InReview→Rejected; schedule Approved→Scheduled; publish Approved/Scheduled→Published; correct Published→Corrected; publish_corrected Corrected→Published (new snapshot/event); unpublish Published/Corrected→Unpublished; republish Unpublished→Published (new authorized event/snapshot); retract Published/Corrected/Unpublished→Retracted; withdraw Draft/Submitted/InTriage/ChangesRequested/Approved/Scheduled→Withdrawn where policy permits | Every transition uses expected-version guard, authorization, reason/decision where required, exact snapshot and append-only history. Return from triage/review uses ChangesRequested. Resubmit retains submission ID but starts a new review cycle and pins a new frozen revision/snapshot. Rejected/Withdrawn/Retracted terminal; Unpublished permits only explicit republish or retract. Reviewer cannot decide/publish outside assigned scope. |
| editorial_assignment | Proposed, Active, Completed, Revoked, ConflictBlocked | assign ∅→Proposed; accept Proposed→Active; complete Active→Completed; revoke Proposed/Active→Revoked; block_conflict Proposed/Active→ConflictBlocked | New assignment gets new identity; no reopening Completed/Revoked/ConflictBlocked. COI and reviewer eligibility before restricted access and decision; explicit audited exception only. |
| appeal | Submitted, AdmissibilityReview, AcceptedForReview, RejectedAsInadmissible, Decided, Withdrawn | submit ∅→Submitted; triage Submitted→AdmissibilityReview; admit AdmissibilityReview→AcceptedForReview; reject_inadmissible Submitted/AdmissibilityReview→RejectedAsInadmissible; decide AcceptedForReview→Decided; withdraw Submitted/AdmissibilityReview→Withdrawn | Decided requires exactly one immutable outcome Uphold/ReopenReview/Remand, original decision version, grounds/evidence snapshot, actor and rationale. RejectedAsInadmissible/Decided/Withdrawn terminal. One appeal per immutable decision version. No outcome directly publishes. |
| publication_schedule (one attempt) | Draft, Scheduled, Cancelled, Executed, Failed | create ∅→Draft; schedule Draft→Scheduled; cancel Scheduled→Cancelled; execute Scheduled→Executed; fail Scheduled→Failed | Failed/Cancelled terminal per attempt. Retry creates a new schedule-attempt identity, linked by operation/correlation context; never Failed→Scheduled on the same attempt. Execution rechecks exact revision, decision, policy, rights and authorization; failure emits no publication event. |

**Publication invariants.** Republish is a new explicit authorized command Unpublished→Published, creates a new append-only publication_event and exact snapshot, and is forbidden after Retracted. Correction and retraction preserve all prior events/notices. Emergency unpublish is a distinct privileged operation: immediate fail-closed visibility suppression; mandatory reason, actor, timestamp, operation identity, durable audit and post-incident editorial review. Review outcome never silently republishes. Exact permission key remains ADR-010; synchronous cache/event boundary remains EVT-OPEN-006.

**Future tests — criteria only, not executed:**
- CT-EDIT-05 canonical machine state codes vs display labels; every legal edge and rejection of unlisted edges; triage return and review return; same submission identity/new cycle/new snapshot on resubmit; stale version and frozen-revision guards.
- CT-EDIT-06 immutable appeal outcome allowlist; Uphold leaves original decision; ReopenReview creates new cycle; Remand routes to authorized editor; no appeal outcome directly publishes; terminal appeal and one appeal per decision version.
- CT-EDIT-07 one publication_schedule identity per attempt; failed attempt terminal; retry new attempt identity; failure produces no publication event; idempotent replay and current authorization/eligibility recheck.
- CT-EDIT-08 republish after Unpublished creates new event/snapshot; no republish after Retracted; historical events/notices immutable; exact snapshot pinning.
- CT-EDIT-09 emergency unpublish capability/SoD/reason/audit, immediate fail-closed public visibility, mandatory post-review and no automatic republish; technical administrator cannot gain editorial permission.
- Shared CT-X: stale-version, authorization, idempotency/replay, immutable snapshot, provenance, COI, event invalidation and consumer projection reconciliation.
No contract, runtime, database, concurrency, security or projection tests have been executed by this design update.

## 17. P-03 Import & Data Quality — accepted transition guards

Owner accepted P03-01..05, option A throughout. The following rules refine the candidate matrix in §3.7 and supersede its shorthand phrases “reject/cancel before apply”, “retry safe prior stage” and “resume Applying”.

### 17.1 import_job

- Pre-apply states (Received, Quarantined, Inspecting, Validating, Staged, PreviewReady, AwaitingApproval) may transition to Cancelled or Rejected only while no owner apply command has been dispatched and before entering Applying. Both outcomes are terminal.
- AwaitingApproval → Applying requires valid, unconsumed approval pinned to the exact package fingerprint and preview/staging snapshot.
- Once Applying is entered, Cancelled and Rejected are forbidden. An operator stop request prevents further dispatch and routes the job to NeedsReconciliation; already dispatched/in-flight commands are not assumed cancelled.
- Retry/resume retains the same import_job_id and operation_id, continues from the last durably confirmed checkpoint, and never replays an owner operation with a confirmed receipt. An unconfirmed command may be retried only with the same idempotency key and unchanged payload, target and snapshot.
- Partial/unknown application transitions Applying → NeedsReconciliation. The job can resume applying only after every in-flight/uncertain command has been reconciled and remaining commands are safe to dispatch. Applied requires all dispatched commands to be accounted for.
- Applied → Reported requires the final reporting gate in §17.4. FailedTerminal is terminal; recovery after terminal failure, if semantically needed, is a separate approved operation and not a reset of this job.

### 17.2 staging_record and owner receipts

Applying → ReconciliationRequired is required whenever the owner effect is uncertain. A matching durable owner receipt with Applied resolves to Applied; a final approved Skipped receipt resolves to Skipped. If the owner confirms no effect, the same command may be retried using the same idempotency key; the staging record remains under reconciliation until the retry outcome is confirmed. Unknown, missing, mismatched, conflicting or stale receipts do not resolve the record. Rejected, Conflict and NeedsReview require explicit resolution and evidence before a final disposition. No operator may manually assert Applied without owner evidence. Receipt/history facts are append-only.

### 17.3 Owner-local receipt boundary

Each owner module durably records its own receipt/disposition (Applied, Skipped, Rejected, Conflict, NeedsReview, NotApplicableApproved) in its own persistence boundary. Import & Data Quality consumes the receipt through the owner command/response contract or an explicitly approved asynchronous delivery path and records its own reconciliation summary. No central receipt registry and no cross-module persistence writes are introduced.

### 17.4 Reported gate

Reported requires: (1) every staging record has a final accounted disposition; (2) every dispatched owner command has a matching durable owner receipt or explicit NotApplicableApproved; (3) no unresolved reconciliation item or open conflict remains; (4) package fingerprint and approved preview snapshot still match; (5) immutable report snapshot includes totals, failures/skips/conflicts, warnings, target mappings and provenance. Final Skipped and Failed outcomes are allowed when explicit and included in the report. Reported never means that every record was successfully applied.

Future tests: CT-ING-01..06 plus shared idempotency, local atomicity, owner-boundary and recovery suites. None executed.

## P-04 — accepted owner lifecycle refinements

The following transitions and guards supersede any less-specific wording in the candidate rows above.

### Search & Discovery
- indexing_job: retry/resume is permitted from CompletedWithErrors and FailedRetryable to Queued, then Queued→Running. Resume retains the same logical job identity and pinned source/config/visibility/ACL watermarks; only unconfirmed work is retried. Completed work is not replayed. FailedTerminal, Cancelled and Superseded are terminal.
- search_config_version: Draft→Validated→Active; Active→Superseded; Draft/Validated→Rejected. Activated versions are immutable. Rollback is performed by validating and activating a new version; Superseded is not reopened.

### Learning
- learning_path: Draft→Validated→Published; Published→Suspended; Suspended→Published only by explicit reinstatement after eligibility checks; Published/Suspended→Superseded; Draft/Validated/Suspended/Superseded→Retired. Retired is terminal.
- learning_step retains its own lifecycle and exact path-version binding. Path suspension or retirement does not cascade step state transitions. A step is not served unless its exact parent path version is Published and eligible. Reinstatement requires explicit path action; no implicit step activation occurs.
- learning_progress_event remains append-only and user-scoped. Path lifecycle does not rewrite or erase progress history; privacy/retention remains gated.

### AI Assistance
- ai_job legal edges: ∅→Queued; Queued→ContextRetrieval or Denied or Cancelled; ContextRetrieval→AwaitingProvider or FailedRetryable or FailedTerminal or Denied or Cancelled; AwaitingProvider→Running or FailedRetryable or FailedTerminal or Denied or Cancelled; Running→Validating or FailedRetryable or FailedTerminal or Cancelled; Validating→Completed or FailedRetryable or FailedTerminal. Completed, FailedTerminal, Cancelled and Denied are terminal. FailedRetryable→Queued is the only retry edge and requires confirmed no-effect/retryable invocation evidence, same operation identity and idempotency keys, and fresh authorization/context checks. Provider-disabled or non-allowlisted requests terminate as Denied before invocation.
- Provider and tool invocations have independent outcomes and idempotency/reconciliation evidence. Tool invocation outcomes are recorded by the existing ai_tool_invocation owner record; provider-call outcome evidence remains owner-local to AI job execution and is mapped during field-level reconciliation. Outcome classes are Pending, Succeeded, FailedRetryable, FailedTerminal, Cancelled and Unknown/NeedsReconciliation. Parent job completion requires all required invocations to have final outcomes. A confirmed invocation is never repeated; unknown outcome remains in reconciliation and blocks unsafe retry. Invocation outcomes do not authorize canonical writes.
- A cancel request during an in-flight provider/tool call does not prove cancellation or absence of side effect. ai_job may become Cancelled only after the invocation owner confirms cancellation/no effect; otherwise the invocation remains unresolved and no retry is allowed until reconciliation establishes a safe outcome.
- ai_suggestion remains noncanonical; human acceptance triggers a separately authorized owner command.

### Public Experience
- public_page_projection and sitemap_entry rebuilds are new logical attempts. Stale/Invalidated/Failed entries are never served; a new attempt may be enqueued from the current source/version and visibility watermark. Only Ready/current projections are served.
- public_route_alias: PendingReview→Active or Rejected; Active→Redirected or Disabled; Redirected→Disabled; Disabled→Active only after fresh route uniqueness, loop, target publication and visibility checks. Redirected and Rejected are terminal; no automatic reactivation.

### Administration & Audit
- governance_request: ∅→Draft→Submitted→UnderReview; UnderReview→Approved or Rejected; Draft/Submitted→Withdrawn; Approved→Executed only on matching owner receipt; Approved→Failed only on explicit terminal owner failure; Approved→NeedsReconciliation on unknown/ambiguous outcome; NeedsReconciliation→Executed only on matching applied receipt, or →Approved for safe same-key retry only after owner confirms no effect and request remains valid. Rejected, Withdrawn, Executed and Failed are terminal. A retry never creates a new idempotency key.
- admin_setting remains restricted to allowlisted non-domain settings. audit_event is append-only with no update/delete lifecycle.

These are design-level transitions; physical field mapping and executable enforcement remain open. No new tables/columns are approved.

## 18. P-05 — cross-cutting transition contract

Owner accepted all six P-05 recommendations A. The following rules apply to the 12 owner-local lifecycle ledgers and aggregate commands as design constraints, without adding fields or closing independent policy gates.

### 18.1 Per-transition field applicability (LSM-XW-020)
- Mandatory base: owner aggregate identity, transition_code, actor_kind/ref, occurred_at, recorded_at, and resulting aggregate_version_after for mutable versioned aggregates.
- operation_id is mandatory for side-effecting, retryable, multi-step or reconcilable commands. correlation_id is mandatory for multi-step/cross-module orchestration. causation_id is mandatory for command/event-derived transitions and omitted only for an independently initiated transition.
- reason_code/text, decision_ref and context_snapshot_ref have per-transition applicability. The final registry must declare Required/Optional/NotApplicable for each; privileged, terminal, exception, merge/retire/revoke/retract transitions require reason; formal decision transitions require decision_ref; snapshot-bound transitions require exact snapshot identity.
- Event applicability is declared separately as Required/Conditional/None. No event is inferred from state mutation alone.

### 18.2 Authorization guards (LSM-XW-021)
All protected transitions require server-side authorization at the owner boundary, default deny, deny-overrides-allow and all mandatory constraints. Evaluate principal, action/capability, exact resource, lifecycle/visibility, scope and grant validity. Self-grant/self-escalation/self-approval are denied; SoD/COI guards apply to sensitive decisions. Emergency access requires a distinct time-bounded grant, step-up, reason, durable audit and post-use review. Exact capability/role/scope assignments remain ADR-010 work.

### 18.3 Typed-reference guards (LSM-XW-022)
Every referenced object is resolved by its owner using a field-specific target-kind allowlist and exact version/snapshot rules. Wrong kind/subtype, missing/ambiguous/stale target, resolver failure or insufficient permission fails closed. Historical refs are immutable; canonical resolution is separate from stored requested identity. TR-OPEN-001..008 owner decisions are accepted in Typed Reference Registry §11; resolver behavior, authorization/visibility and contract tests remain unverified.

### 18.4 Event applicability (LSM-XW-023)
A transition emits only events explicitly registered for its transition code and approved producer/consumer edge. No event is inferred by convention. Consumers validate schema/producer/version and recheck authorization/visibility at the enforcement boundary. Existing local outbox/inbox and at-least-once idempotent processing remain constraints where an approved async edge exists; no exactly-once guarantee is made. EVT-OPEN-001..008 remain open.

### 18.5 Version and provenance (LSM-XW-024)
Mutable aggregates have one owner-controlled monotonic version and expected-version guard; immutable facts use fact identity/revision; derived projections use build generation plus source watermark. Child facts pin exact parent snapshot when semantically dependent. Event schema version, aggregate version and source snapshot revision are distinct. Exact aggregate-by-aggregate mapping remains for P-06.

### 18.6 Privacy and retention (LSM-XW-025)
No retention durations, erasure/anonymization procedures or legal-hold semantics are introduced. Operational expiry is not personal-data erasure. Minimize personal data in event, audit, transition and snapshot context; never store secrets there. LDM-OPEN-011 remains deferred and blocking for personal-data lifecycle implementation.

Future shared test criteria must cover field applicability, deny/SoD/COI/emergency guards, typed resolver fail-closed behavior, event opt-in/edge allowlists, version monotonicity/snapshot pinning and privacy minimization. No tests are executed by this design update.

## 19. P-06 — transition-code inventory and normalization review

The 50 aggregate state-machine rows contain **296 transition edges**. The action token preceding each state edge is the current candidate transition-code label; the intended code namespace is aggregate_kind-scoped, not global. A static extraction found 295 distinct aggregate-scoped labels across the 296 edges. The following index is derived from the existing state-machine expressions; it does not silently approve ambiguous labels.

| Aggregate kind | Edge count | Candidate transition-code labels |
|---|---:|---|
| `user_account` | 7 | `create`, `activate`, `suspend`, `reinstate`, `lock`, `unlock`, `deactivate` |
| `credential_reference` | 6 | `register`, `verify`, `expire`, `revoke`, `compromise`, `revoke_compromised` |
| `access_grant` | 6 | `request`, `approve`, `suspend`, `reinstate`, `revoke`, `expire` |
| `access_policy` | 4 | `create`, `activate`, `supersede`, `retire` |
| `policy_assignment` | 6 | `assign`, `activate`, `suspend`, `reinstate`, `revoke`, `expire` |
| `user_session` | 3 | `establish`, `revoke`, `expire` |
| `knowledge_entity` | 5 | `register`, `protect`, `unprotect`, `retire`, `merge_source` |
| `entity_alias` | 4 | `propose`, `approve`, `reject`, `retire` |
| `external_identifier` | 4 | `register`, `verify`, `reject`, `revoke` |
| `duplicate_candidate` | 5 | `detect`, `review`, `confirm`, `dismiss`, `supersede` |
| `merge_operation` | 9 | `propose`, `approve`, `start`, `partial`, `resume`, `complete`, `reject`, `cancel`, `fail` |
| `retire_operation` | 6 | `propose`, `approve`, `apply`, `partial`, `resume`, `complete` |
| `merge_consumer_status` | 5 | `begin`, `acknowledge`, `block`, `fail`, `retry` |
| `content_item` | 5 | `create`, `activate`, `freeze`, `reopen`, `retire` |
| `content_revision` | 5 | `create`, `validate`, `freeze`, `supersede`, `withdraw` |
| `media_asset` | 2 | **create/ingest†**, `retire` |
| `content_asset_reference` | 4 | `attach`, `validate`, `invalidate`, `remove` |
| `localization_lineage` | 6 | `create`, `start`, `submit_review`, `align`, `supersede`, `discontinue` |
| `claim_profile` | 4 | `create`, `activate`, `supersede`, `withdraw` |
| `hypothesis_profile` | 4 | `create`, `activate`, `supersede`, `withdraw` |
| `argument_record` | 6 | `create`, `validate_complete`, `submit_review`, `accept`, `supersede`, `withdraw` |
| `evidence_record` | 5 | `create`, `validate`, `assess`, `supersede`, `withdraw` |
| `evidence_claim_association` | 5 | `propose`, `activate`, `challenge`, `resolve`, `withdraw` |
| `source_profile` | 6 | `create`, `verify`, `restrict`, `reinstate`, `supersede`, `withdraw` |
| `assessment_method` | 4 | `create`, `activate`, `deprecate`, `retire` |
| `relation_group` | 4 | `create`, `activate`, `deprecate`, `retire` |
| `relation_type` | 4 | `create`, `activate`, `deprecate`, `retire` |
| `relation` | 7 | `create`, `validate`, `activate`, `challenge`, `resolve`, `supersede`, `retire` |
| `submission` | 15 | `create`, `submit`, `triage`, `start_review`, `request_changes`, `resubmit`, `approve`, `reject`, `schedule`, `publish`, `correct`, `publish_corrected`, `retract`, `unpublish`, `withdraw` |
| `editorial_assignment` | 5 | `assign`, `accept`, `complete`, `revoke`, `block_conflict` |
| `appeal` | 6 | `submit`, `triage`, `admit`, `reject_inadmissible`, `decide`, `withdraw` |
| `publication_schedule` | 6 | `create`, `schedule`, `cancel`, `execute`, `fail`, `retry` |
| `import_job` | 12 | `receive`, `quarantine`, `inspect`, `validate`, `stage`, `preview`, `request_approval`, `apply`, `applied`, `report`, **partial/uncertain†**, `terminal` |
| `quarantine_object` | 5 | `receive`, `inspect`, `clear`, `reject`, `expire` |
| `staging_record` | 9 | `create`, `validate`, `conflict`, `resolve`, `approve`, `apply`, **confirmed†**, `uncertain` |
| `import_preview` | 4 | `build`, `ready`, `invalidate`, `supersede` |
| `import_approval` | 5 | `request`, `approve`, `revoke`, `expire`, `consume` |
| `data_quality_issue` | 6 | `detect`, `triage`, `plan`, `resolve`, `accept_risk`, `reopen` |
| `indexing_job` | 9 | `enqueue`, `start`, `complete`, `partial`, `retry`, `retryable_failure`, `terminal_failure`, `cancel`, `supersede` |
| `search_config_version` | 5 | `create`, `validate`, `activate`, `supersede`, `reject` |
| `learning_path` | 7 | `create`, `validate`, `publish`, `suspend`, `reinstate`, `supersede`, `retire` |
| `learning_step` | 7 | `create`, `validate`, `activate`, `suspend`, `reinstate`, `supersede`, `remove` |
| `ai_scenario` | 6 | `create`, `validate`, `activate`, `suspend`, `reinstate`, `retire` |
| `ai_job` | 11 | `enqueue`, `retrieve`, `invoke`, `provider_started`, `validate`, `complete`, `retryable_failure`, `terminal_failure`, `retry`, `cancel`, `deny` |
| `ai_suggestion` | 6 | `create`, `validate`, `request_decision`, **accept/reject†**, `expire`, `supersede` |
| `public_page_projection` | 6 | `request_build`, `start`, `complete`, `source_changed`, `invalidate`, `fail` |
| `public_route_alias` | 6 | `propose`, `approve`, `redirect`, `disable`, `reject`, `reactivate` |
| `sitemap_entry` | 5 | `enqueue`, `include`, `exclude`, `source_changed`, `invalidate` |
| `governance_request` | 10 | `create`, `submit`, `review`, **approve/reject†**, `withdraw`, `owner_receipt`, `terminal_owner_failure`, `unknown_outcome`, `matching_receipt`, `confirmed_no_effect` |
| `admin_setting` | 4 | `propose`, `activate`, `supersede`, `disable` |

† Owner decision required before these labels can become stable machine codes:
- `media_asset`: `create/ingest` combines two entry paths into one label.
- `import_job`: `partial/uncertain` combines two reconciliation causes.
- `ai_suggestion`: `accept/reject` combines two opposite terminal outcomes.
- `governance_request`: `approve/reject` combines two opposite outcomes.
- `staging_record`: `confirmed` is reused for both an applied/skipped owner receipt and a confirmed no-effect retry path. The latter currently has no explicit from_state/to_state edge.

All other extracted action labels are lowercase snake_case and unique within their aggregate namespace. The four composite labels and the duplicated `confirmed` label must be split into unambiguous codes and explicit state edges before the transition registry and per-code field applicability profiles can be considered final.

### P-06 acceptance criteria — future tests, not executed
- CT-LIFE-01: every one of the 296 declared edges has a stable aggregate-scoped code, exact from/to state, command and guards; duplicate/ambiguous codes are rejected.
- CT-LIFE-02: every declared edge succeeds under valid conditions; every unlisted edge/state pair is rejected without mutation.
- CT-LIFE-03: every transition code has Required/Optional/NotApplicable applicability for operation, correlation, causation, reason, decision, snapshot, resulting version and event.
- CT-LIFE-04: event applicability is None unless an explicitly approved producer/consumer edge is registered; no transition implicitly emits an event.

This index verifies structural coverage of all 50 aggregate kinds and all 296 transition edges. It does not close the five normalization cases, field-profile completion, owner allowlist gates, runtime tests or PM-AUD-005. No SQL/DDL/migration or physical-model acceptance is authorized.

## 20. P-06 — owner-approved transition normalization and per-transition field profiles

This section supersedes the pre-decision transition inventory in §19. Owner decision recorded 2026-12-18: all five transition-code recommendations A are accepted. The five ambiguous groups are normalized as follows:

| Aggregate | Stable transition code | Exact edge / semantics |
|---|---|---|
| `media_asset` | `create` | ∅→Active; new asset identity and initial metadata. |
| `media_asset` | `ingest` | ∅→Active; ingestion entry path, distinct command from create. |
| `import_job` | `partial_apply` | Applying→NeedsReconciliation; partial/unknown owner-command outcome. |
| `import_job` | `uncertain_apply` | Applying→NeedsReconciliation; effect cannot be established from current evidence. |
| `ai_suggestion` | `accept` | AwaitingHumanDecision→Accepted; authorized owner command; AI does not write canonical target. |
| `ai_suggestion` | `reject` | AwaitingHumanDecision→Rejected; immutable human decision. |
| `governance_request` | `approve` | UnderReview→Approved. |
| `governance_request` | `reject` | UnderReview→Rejected. |
| `staging_record` | `owner_receipt_applied` | Applying→Applied; matching owner-local durable receipt confirms application. |
| `staging_record` | `owner_receipt_skipped` | Applying→Skipped; matching owner-local durable receipt confirms approved skip. |
| `staging_record` | `confirm_no_effect` | ReconciliationRequired→Approved; matching owner evidence proves no effect, allowing same-key retry only. |

`retire_operation.reject` and `retire_operation.cancel` are separate stable commands, both legal only before Applying.

### 20.1 Per-transition field applicability

Profiles use `Required`, `Optional`, or `NotApplicable`. Required fields reject commands when absent; NotApplicable fields are omitted rather than populated with defaults. These profiles do not add physical columns.

| Aggregate | Transition code | operation_id | correlation_id | causation_id | reason | decision_ref | snapshot_ref | aggregate_version_after | event |
|---|---|---|---|---|---|---|---|---|---|
| `user_account` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `user_account` | `activate` | Required | Optional | Required | Optional | Optional | Optional | Required | NotApplicable* |
| `user_account` | `suspend` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `user_account` | `reinstate` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `user_account` | `lock` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `user_account` | `unlock` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `user_account` | `deactivate` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `credential_reference` | `register` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `credential_reference` | `verify` | Required | Optional | Required | Optional | Required | Optional | Required | NotApplicable* |
| `credential_reference` | `expire` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `credential_reference` | `revoke` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `credential_reference` | `compromise` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `credential_reference` | `revoke_compromised` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `access_grant` | `request` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `access_grant` | `approve` | Required | Required | Optional | Optional | Required | Required | Required | NotApplicable* |
| `access_grant` | `suspend` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `access_grant` | `reinstate` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `access_grant` | `revoke` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `access_grant` | `expire` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `access_policy` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `access_policy` | `activate` | Required | Optional | Required | Optional | Optional | Optional | Required | NotApplicable* |
| `access_policy` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `access_policy` | `retire` | Required | Required | Required | Required | Required | Optional | Required | NotApplicable* |
| `policy_assignment` | `assign` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `policy_assignment` | `activate` | Required | Optional | Required | Optional | Optional | Optional | Required | NotApplicable* |
| `policy_assignment` | `suspend` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `policy_assignment` | `reinstate` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `policy_assignment` | `revoke` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `policy_assignment` | `expire` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `user_session` | `establish` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `user_session` | `revoke` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `user_session` | `expire` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `knowledge_entity` | `register` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `knowledge_entity` | `protect` | Required | Optional | Optional | Required | Required | Optional | Required | NotApplicable* |
| `knowledge_entity` | `unprotect` | Required | Optional | Optional | Required | Required | Optional | Required | NotApplicable* |
| `knowledge_entity` | `retire` | Required | Required | Required | Required | Required | Optional | Required | NotApplicable* |
| `knowledge_entity` | `merge_source` | Required | Required | Required | Required | Required | Required | Required | NotApplicable* |
| `entity_alias` | `propose` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `entity_alias` | `approve` | Required | Required | Optional | Optional | Required | Required | Required | NotApplicable* |
| `entity_alias` | `reject` | Required | Optional | Optional | Required | Required | Required | Required | NotApplicable* |
| `entity_alias` | `retire` | Required | Required | Required | Required | Required | Optional | Required | NotApplicable* |
| `external_identifier` | `register` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `external_identifier` | `verify` | Required | Optional | Required | Optional | Required | Optional | Required | NotApplicable* |
| `external_identifier` | `reject` | Required | Optional | Optional | Required | Required | Required | Required | NotApplicable* |
| `external_identifier` | `revoke` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `duplicate_candidate` | `detect` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `duplicate_candidate` | `review` | Required | Optional | Optional | Optional | Required | Optional | Required | NotApplicable* |
| `duplicate_candidate` | `confirm` | Required | Optional | Optional | Optional | Required | Optional | Required | NotApplicable* |
| `duplicate_candidate` | `dismiss` | Required | Optional | Optional | Optional | Required | Optional | Required | NotApplicable* |
| `duplicate_candidate` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `merge_operation` | `propose` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `merge_operation` | `approve` | Required | Required | Optional | Optional | Required | Required | Required | NotApplicable* |
| `merge_operation` | `start` | Required | Required | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `merge_operation` | `partial` | Required | Required | Optional | Required | Optional | Required | Required | NotApplicable* |
| `merge_operation` | `resume` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `merge_operation` | `complete` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `merge_operation` | `reject` | Required | Optional | Optional | Required | Required | Required | Required | NotApplicable* |
| `merge_operation` | `cancel` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `merge_operation` | `fail` | Required | Required | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `retire_operation` | `propose` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `retire_operation` | `approve` | Required | Required | Optional | Optional | Required | Required | Required | NotApplicable* |
| `retire_operation` | `apply` | Required | Required | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `retire_operation` | `partial` | Required | Required | Optional | Required | Optional | Required | Required | NotApplicable* |
| `retire_operation` | `resume` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `retire_operation` | `complete` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `retire_operation` | `reject` | Required | Optional | Optional | Required | Required | Required | Required | NotApplicable* |
| `retire_operation` | `cancel` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `merge_consumer_status` | `begin` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `merge_consumer_status` | `acknowledge` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `merge_consumer_status` | `block` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `merge_consumer_status` | `fail` | Required | Required | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `merge_consumer_status` | `retry` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `content_item` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `content_item` | `activate` | Required | Optional | Required | Optional | Optional | Optional | Required | NotApplicable* |
| `content_item` | `freeze` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `content_item` | `reopen` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `content_item` | `retire` | Required | Required | Required | Required | Required | Optional | Required | NotApplicable* |
| `content_revision` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `content_revision` | `validate` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `content_revision` | `freeze` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `content_revision` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `content_revision` | `withdraw` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `media_asset` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `media_asset` | `ingest` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `media_asset` | `retire` | Required | Required | Required | Required | Required | Optional | Required | NotApplicable* |
| `content_asset_reference` | `attach` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `content_asset_reference` | `validate` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `content_asset_reference` | `invalidate` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `content_asset_reference` | `remove` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `localization_lineage` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `localization_lineage` | `start` | Required | Required | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `localization_lineage` | `submit_review` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `localization_lineage` | `align` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `localization_lineage` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `localization_lineage` | `discontinue` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `claim_profile` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `claim_profile` | `activate` | Required | Optional | Required | Optional | Optional | Optional | Required | NotApplicable* |
| `claim_profile` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `claim_profile` | `withdraw` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `hypothesis_profile` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `hypothesis_profile` | `activate` | Required | Optional | Required | Optional | Optional | Optional | Required | NotApplicable* |
| `hypothesis_profile` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `hypothesis_profile` | `withdraw` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `argument_record` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `argument_record` | `validate_complete` | Required | Optional | Optional | Optional | Required | Optional | Required | NotApplicable* |
| `argument_record` | `submit_review` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `argument_record` | `accept` | Required | Optional | Optional | Optional | Required | Required | Required | NotApplicable* |
| `argument_record` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `argument_record` | `withdraw` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `evidence_record` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `evidence_record` | `validate` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `evidence_record` | `assess` | Required | Optional | Optional | Optional | Required | Optional | Required | NotApplicable* |
| `evidence_record` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `evidence_record` | `withdraw` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `evidence_claim_association` | `propose` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `evidence_claim_association` | `activate` | Required | Optional | Required | Optional | Optional | Optional | Required | NotApplicable* |
| `evidence_claim_association` | `challenge` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `evidence_claim_association` | `resolve` | Required | Required | Optional | Required | Required | Optional | Required | NotApplicable* |
| `evidence_claim_association` | `withdraw` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `source_profile` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `source_profile` | `verify` | Required | Optional | Required | Optional | Required | Optional | Required | NotApplicable* |
| `source_profile` | `restrict` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `source_profile` | `reinstate` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `source_profile` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `source_profile` | `withdraw` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `assessment_method` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `assessment_method` | `activate` | Required | Optional | Required | Optional | Optional | Optional | Required | NotApplicable* |
| `assessment_method` | `deprecate` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `assessment_method` | `retire` | Required | Required | Required | Required | Required | Optional | Required | NotApplicable* |
| `relation_group` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `relation_group` | `activate` | Required | Optional | Required | Optional | Optional | Optional | Required | NotApplicable* |
| `relation_group` | `deprecate` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `relation_group` | `retire` | Required | Required | Required | Required | Required | Optional | Required | NotApplicable* |
| `relation_type` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `relation_type` | `activate` | Required | Optional | Required | Optional | Optional | Optional | Required | NotApplicable* |
| `relation_type` | `deprecate` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `relation_type` | `retire` | Required | Required | Required | Required | Required | Optional | Required | NotApplicable* |
| `relation` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `relation` | `validate` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `relation` | `activate` | Required | Optional | Required | Optional | Optional | Optional | Required | NotApplicable* |
| `relation` | `challenge` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `relation` | `resolve` | Required | Required | Optional | Required | Required | Optional | Required | NotApplicable* |
| `relation` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `relation` | `retire` | Required | Required | Required | Required | Required | Optional | Required | NotApplicable* |
| `submission` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `submission` | `submit` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `submission` | `triage` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `submission` | `start_review` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `submission` | `request_changes` | Required | Optional | Optional | Optional | Required | Optional | Required | NotApplicable* |
| `submission` | `resubmit` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `submission` | `approve` | Required | Required | Optional | Optional | Required | Required | Required | NotApplicable* |
| `submission` | `reject` | Required | Optional | Optional | Required | Required | Required | Required | NotApplicable* |
| `submission` | `schedule` | Required | Required | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `submission` | `publish` | Required | Required | Optional | Optional | Required | Required | Required | NotApplicable* |
| `submission` | `correct` | Required | Optional | Optional | Required | Required | Required | Required | NotApplicable* |
| `submission` | `publish_corrected` | Required | Required | Required | Required | Required | Required | Required | NotApplicable* |
| `submission` | `retract` | Required | Required | Required | Required | Required | Required | Required | NotApplicable* |
| `submission` | `unpublish` | Required | Required | Required | Required | Required | Required | Required | NotApplicable* |
| `submission` | `withdraw` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `editorial_assignment` | `assign` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `editorial_assignment` | `accept` | Required | Optional | Optional | Optional | Required | Required | Required | NotApplicable* |
| `editorial_assignment` | `complete` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `editorial_assignment` | `revoke` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `editorial_assignment` | `block_conflict` | Required | Optional | Optional | Required | Required | Optional | Required | NotApplicable* |
| `appeal` | `submit` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `appeal` | `triage` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `appeal` | `admit` | Required | Optional | Optional | Optional | Required | Optional | Required | NotApplicable* |
| `appeal` | `reject_inadmissible` | Required | Optional | Optional | Optional | Required | Optional | Required | NotApplicable* |
| `appeal` | `decide` | Required | Optional | Optional | Optional | Required | Optional | Required | NotApplicable* |
| `appeal` | `withdraw` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `publication_schedule` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `publication_schedule` | `schedule` | Required | Required | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `publication_schedule` | `cancel` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `publication_schedule` | `execute` | Required | Required | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `publication_schedule` | `fail` | Required | Required | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `publication_schedule` | `retry` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `import_job` | `receive` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `import_job` | `quarantine` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `import_job` | `inspect` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `import_job` | `validate` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `import_job` | `stage` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `import_job` | `preview` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `import_job` | `request_approval` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `import_job` | `apply` | Required | Required | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `import_job` | `applied` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `import_job` | `report` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `import_job` | `cancel` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `import_job` | `reject` | Required | Optional | Optional | Required | Required | Required | Required | NotApplicable* |
| `import_job` | `partial_apply` | Required | Required | Optional | Required | Optional | Required | Required | NotApplicable* |
| `import_job` | `uncertain_apply` | Required | Required | Optional | Required | Optional | Required | Required | NotApplicable* |
| `import_job` | `resume` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `import_job` | `terminal_failure` | Required | Required | Required | Required | Optional | Optional | Required | NotApplicable* |
| `quarantine_object` | `receive` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `quarantine_object` | `inspect` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `quarantine_object` | `clear` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `quarantine_object` | `reject` | Required | Optional | Optional | Required | Required | Required | Required | NotApplicable* |
| `quarantine_object` | `expire` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `staging_record` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `staging_record` | `validate` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `staging_record` | `conflict` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `staging_record` | `resolve` | Required | Required | Optional | Required | Required | Optional | Required | NotApplicable* |
| `staging_record` | `approve` | Required | Required | Optional | Optional | Required | Required | Required | NotApplicable* |
| `staging_record` | `apply` | Required | Required | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `staging_record` | `owner_receipt_applied` | Required | Required | Required | Required | Optional | Required | Required | NotApplicable* |
| `staging_record` | `owner_receipt_skipped` | Required | Required | Required | Required | Optional | Required | Required | NotApplicable* |
| `staging_record` | `uncertain` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `staging_record` | `confirm_no_effect` | Required | Required | Required | Required | Required | Required | Required | NotApplicable* |
| `import_preview` | `build` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `import_preview` | `ready` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `import_preview` | `invalidate` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `import_preview` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `import_approval` | `request` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `import_approval` | `approve` | Required | Required | Optional | Optional | Required | Required | Required | NotApplicable* |
| `import_approval` | `revoke` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `import_approval` | `expire` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `import_approval` | `consume` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `data_quality_issue` | `detect` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `data_quality_issue` | `triage` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `data_quality_issue` | `plan` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `data_quality_issue` | `resolve` | Required | Required | Optional | Required | Required | Optional | Required | NotApplicable* |
| `data_quality_issue` | `accept_risk` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `data_quality_issue` | `reopen` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `indexing_job` | `enqueue` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `indexing_job` | `start` | Required | Required | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `indexing_job` | `complete` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `indexing_job` | `partial` | Required | Required | Optional | Required | Optional | Required | Required | NotApplicable* |
| `indexing_job` | `retry` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `indexing_job` | `retryable_failure` | Required | Required | Required | Required | Optional | Optional | Required | NotApplicable* |
| `indexing_job` | `terminal_failure` | Required | Required | Required | Required | Optional | Optional | Required | NotApplicable* |
| `indexing_job` | `cancel` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `indexing_job` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `search_config_version` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `search_config_version` | `validate` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `search_config_version` | `activate` | Required | Optional | Required | Optional | Optional | Optional | Required | NotApplicable* |
| `search_config_version` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `search_config_version` | `reject` | Required | Optional | Optional | Required | Required | Required | Required | NotApplicable* |
| `learning_path` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `learning_path` | `validate` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `learning_path` | `publish` | Required | Required | Optional | Optional | Required | Required | Required | NotApplicable* |
| `learning_path` | `suspend` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `learning_path` | `reinstate` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `learning_path` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `learning_path` | `retire` | Required | Required | Required | Required | Required | Optional | Required | NotApplicable* |
| `learning_step` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `learning_step` | `validate` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `learning_step` | `activate` | Required | Optional | Required | Optional | Optional | Optional | Required | NotApplicable* |
| `learning_step` | `suspend` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `learning_step` | `reinstate` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `learning_step` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `learning_step` | `remove` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `ai_scenario` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `ai_scenario` | `validate` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `ai_scenario` | `activate` | Required | Optional | Required | Optional | Optional | Optional | Required | NotApplicable* |
| `ai_scenario` | `suspend` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `ai_scenario` | `reinstate` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `ai_scenario` | `retire` | Required | Required | Required | Required | Required | Optional | Required | NotApplicable* |
| `ai_job` | `enqueue` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `ai_job` | `retrieve` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `ai_job` | `invoke` | Required | Required | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `ai_job` | `provider_started` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `ai_job` | `validate` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `ai_job` | `complete` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `ai_job` | `retryable_failure` | Required | Required | Required | Required | Optional | Optional | Required | NotApplicable* |
| `ai_job` | `terminal_failure` | Required | Required | Required | Required | Optional | Optional | Required | NotApplicable* |
| `ai_job` | `retry` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `ai_job` | `cancel` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `ai_job` | `deny` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `ai_suggestion` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `ai_suggestion` | `validate` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `ai_suggestion` | `request_decision` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `ai_suggestion` | `accept` | Required | Optional | Optional | Optional | Required | Required | Required | NotApplicable* |
| `ai_suggestion` | `reject` | Required | Optional | Optional | Required | Required | Required | Required | NotApplicable* |
| `ai_suggestion` | `expire` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `ai_suggestion` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `public_page_projection` | `request_build` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `public_page_projection` | `start` | Required | Required | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `public_page_projection` | `complete` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `public_page_projection` | `source_changed` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `public_page_projection` | `invalidate` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `public_page_projection` | `fail` | Required | Required | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `public_route_alias` | `propose` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `public_route_alias` | `approve` | Required | Required | Optional | Optional | Required | Required | Required | NotApplicable* |
| `public_route_alias` | `redirect` | Required | Optional | Optional | Required | Optional | Required | Required | NotApplicable* |
| `public_route_alias` | `disable` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `public_route_alias` | `reject` | Required | Optional | Optional | Required | Required | Required | Required | NotApplicable* |
| `public_route_alias` | `reactivate` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `sitemap_entry` | `enqueue` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `sitemap_entry` | `include` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `sitemap_entry` | `exclude` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `sitemap_entry` | `source_changed` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `sitemap_entry` | `invalidate` | Required | Optional | Required | Required | Optional | Optional | Required | NotApplicable* |
| `governance_request` | `create` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `governance_request` | `submit` | Required | Optional | Optional | Optional | Optional | Required | Required | NotApplicable* |
| `governance_request` | `review` | Required | Optional | Optional | Optional | Required | Optional | Required | NotApplicable* |
| `governance_request` | `approve` | Required | Required | Optional | Optional | Required | Required | Required | NotApplicable* |
| `governance_request` | `reject` | Required | Optional | Optional | Required | Required | Required | Required | NotApplicable* |
| `governance_request` | `withdraw` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |
| `governance_request` | `owner_receipt` | Required | Required | Required | Optional | Required | Required | Required | NotApplicable* |
| `governance_request` | `terminal_owner_failure` | Required | Required | Required | Required | Required | Optional | Required | NotApplicable* |
| `governance_request` | `unknown_outcome` | Required | Required | Required | Optional | Optional | Required | Required | NotApplicable* |
| `governance_request` | `matching_receipt` | Required | Required | Required | Optional | Required | Required | Required | NotApplicable* |
| `governance_request` | `confirmed_no_effect` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `admin_setting` | `propose` | Required | Optional | Optional | Optional | Optional | Optional | Required | NotApplicable* |
| `admin_setting` | `activate` | Required | Optional | Required | Optional | Optional | Optional | Required | NotApplicable* |
| `admin_setting` | `supersede` | Required | Optional | Required | Required | Optional | Required | Required | NotApplicable* |
| `admin_setting` | `disable` | Required | Optional | Optional | Required | Optional | Optional | Required | NotApplicable* |

* `event = NotApplicable` for every row because EVT-OPEN-001..008 remain unresolved and no event edge has been approved. Recompute only after an explicit transition/event/producer/consumer edge is owner-approved; never infer an event from a state transition.

Field classification policy:
- `operation_id`: Required for every state-changing command; stable idempotency identity. Exact replay returns the prior outcome; same key with changed payload is rejected.
- `correlation_id`: Required for multi-step, cross-module or owner-orchestrated operations; Optional for self-contained owner-local transitions.
- `causation_id`: Required when caused by a specific prior command, event or owner receipt; Optional for independently initiated commands.
- `reason`: Required for privileged, exceptional, terminal, revocation, retirement, merge, retraction, override and emergency paths; Optional otherwise. The logical reason_code/text pair must not be defaulted.
- `decision_ref`: Required for formal governance/editorial/scientific/security decisions and owner-receipt outcomes; Optional for routine lifecycle commands.
- `snapshot_ref`: Required when a command depends on an exact source revision, policy, manifest, preview, provider/tool input or decision context; Optional otherwise.
- `aggregate_version_after`: Required for every mutable aggregate transition and projection generation transition; immutable facts use their stable fact/revision identity outside this lifecycle registry.

### 20.2 Future acceptance tests — specified, not executed
- CT-LIFE-01: each normalized code maps to one exact aggregate/from_state/to_state command edge; duplicate/ambiguous codes are rejected.
- CT-LIFE-02: legal edges succeed and unlisted edges fail without mutation.
- CT-LIFE-03: all 306 transition codes have a complete Required/Optional/NotApplicable profile; missing Required and supplied NotApplicable values are rejected.
- CT-LIFE-04: no event is emitted without an explicitly approved event edge; current event profile is NotApplicable pending EVT decisions.
- CT-LIFE-05: same operation_id and identical payload is idempotent; same key with changed payload conflicts.

These are future criteria only. No tests were executed and no DDL/SQL/migration is created or authorized by this section.

## 21. P-06 active-gate reconciliation — 2026-12-18

This section supersedes stale open-gate wording in §§8, 10, 18 and 19 where it labels TR-OPEN-001..008 owner decisions as unresolved. All eight decisions are accepted at design level in PHYSICAL_TYPED_REFERENCE_REGISTRY.md §11; 31 field-specific resolver implementations and executable tests remain open. The following independent gates are still active: ADR-010 authorization matrix; EVT-OPEN-001..008; LDM-OPEN-011; ADR-005 content format; ADR-009 DB/constraint semantics; ADR-011 workload baseline; and resolver/runtime/renderer/DB relationship evidence. No executable tests or database validation are claimed.
