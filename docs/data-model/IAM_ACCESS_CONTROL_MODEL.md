# AZH — модель выдачи прав и назначения политик (IAM-02)

**Документ:** AZH-IAM-ACCESS-CONTROL-MODEL  
**Версия:** 0.3.3  
**Дата:** 2026-12-18  
**Статус:** Design baseline — IAM-02-OPEN-01..06 and IAM-03-OPEN-01..05 Accepted by owner on 2026-12-18; ADR-010 exact permissions matrix/provider remain Open; not approved for DDL

## 1. Цель и границы

Документ разделяет прямую выдачу полномочий (access_grant) и назначение ограничительных/контекстных правил (policy_assignment). Он не утверждает полную permissions matrix, identity provider или SQL/DDL/migrations.

Сохраняются принципы ADR-010: deny-by-default; серверная авторизация каждой защищённой операции; учёт action/resource/state/assignment; deny-overrides-allow; separation of duties; техническое администрирование не даёт научных/редакционных прав автоматически.

## 2. Разделение механизмов

### 2.1 access_grant — прямое назначение полномочия

Фиксирует предоставление субъекту конкретной роли ИЛИ конкретного разрешения:
- subject_kind/ref: конечный allowlist (candidate: user account; service principal требует отдельного identity-контракта);
- target_kind/ref: строго Role XOR Permission;
- target_version_no: точная версия роли/разрешения согласно ADR-017;
- scope_kind/ref: область применимости;
- grantor actor; valid_from; valid_until; grant_state;
- revoked_at, created_at, optional decision_ref and operation_id.

Grant не содержит policy rules и не равен policy assignment. Утверждение редакционной заявки, импортного пакета или научной записи само по себе не создаёт IAM grant. Для этого нужна отдельная команда Identity & Access по явному контракту.

### 2.2 access_policy — версионируемая политика

Неизменяемая после активации версия набора правил:
- policy_code, version_no;
- rules_schema_version, rules_payload;
- policy_state: Draft, Active, Superseded, Retired;
- author/time and audit/operation references.

Изменение активной политики создаёт новую версию. Активная версия не редактируется. Rules payload использует schema-versioned ограниченный язык выражений, не произвольный исполняемый код. Неизвестная/невалидная схема или ошибка evaluator трактуется fail-closed.

### 2.3 policy_assignment — применение политики к области

Связывает точную версию политики с областью действия и приоритетом:
- policy_id + policy_version_no;
- scope_kind/ref; priority;
- valid_from; valid_until; assignment_state;
- assigned_by; created_at; revoked_at; operation_id.

Policy assignment не выдаёт роль или permission. Он добавляет ограничения/условия к решению авторизации. Назначение политики — отдельная команда IAM и отдельный audit trail.

## 3. Candidate state and command semantics

| Aggregate | Candidate transitions | Key guards |
|---|---|---|
| access_grant | request ∅→Pending; approve Pending→Active; suspend Active→Suspended; reinstate Suspended→Active; revoke Pending/Active/Suspended→Revoked; expire Active→Expired | requester cannot grant to self or approve own request; grantor has grant-management capability in target scope; target version is grantable; subject and scope resolve; validity interval valid; G-SOD/G-VERSION/G-IDEMP; revocation enforced synchronously |
| access_policy | create ∅→Draft; activate Draft→Active; supersede Active→Superseded; retire Draft/Superseded→Retired | schema/rules validate; policy-management capability; activation audited; activated version immutable |
| policy_assignment | assign ∅→Pending; activate Pending→Active; suspend Active→Suspended; reinstate Suspended→Active; revoke Pending/Active/Suspended→Revoked; expire Active→Expired | policy version exists and is eligible; scope resolves; assigning actor authorized; no self-escalation; priority/composition semantics defined; G-REF/G-SOD/G-VERSION/G-IDEMP |

Expiry is effective immediately when now >= valid_until, irrespective of a background transition to Expired. A scheduler may append the lifecycle transition for history/operations but is not the security enforcement mechanism. Proposed boundary: valid_from inclusive; valid_until exclusive; comparisons use authoritative server UTC time.

## 4. Candidate effective-permission evaluation

For each protected request, the IAM authorization boundary evaluates:
1. authenticated actor and active session;
2. active account and credential/session validity;
3. active grants for subject, exact target version and matching scope/time;
4. role-version composition to its pinned permission versions;
5. policy assignments matching request scope and time;
6. action, resource, resource state, assignment, COI and separation-of-duties constraints;
7. explicit deny precedence. Absence of a positive applicable grant or any unresolved guard means deny.

The result is computed at the authorization boundary. Cached effective permissions may accelerate reads but cannot override revocation, expiry, policy activation or current resource-state checks. Cache invalidation is not the security boundary. Revocation and account/session disablement must be synchronously visible to subsequent protected requests (consistent with EVT-OPEN-006).

## 5. Scope model — owner-approved

- global: scope_ref MUST be NULL;
- module: scope_ref is a registered code from the approved 12-module registry;
- resource: scope_ref is a typed stable reference validated by a field-specific owner resolver.

Unknown scope kinds, malformed kind/ref pairs, unresolved resource refs and out-of-scope operations fail closed. Organization/group scope remains excluded (I-06 Deferred); no membership table or organization grant is introduced.

## 6. Owner decisions

The owner explicitly accepted all five proposals IAM-02-OPEN-01..05 on 2026-12-18. They are binding design decisions for this project. This approval does not constitute executable implementation or physical-model acceptance.

| ID | Decision accepted by owner | Adopted rule |
|---|---|---|
| IAM-02-OPEN-01 | Exact version pinning | Grants pin exact role/permission version; assignments pin exact policy version. No silent floating to latest. |
| IAM-02-OPEN-02 | Finite scope taxonomy | global (NULL ref), module (registered module code), resource (typed owner reference). Organization/group remains Deferred. |
| IAM-02-OPEN-03 | Validity semantics | valid_from inclusive; valid_until exclusive; NULL means no scheduled end; expiry is enforced synchronously at each authorization request. |
| IAM-02-OPEN-04 | Approval and IAM side effects | Domain workflow approval never creates a grant/assignment implicitly. A domain workflow may request a distinct IAM command only through a documented contract. |
| IAM-02-OPEN-05 | Policy conflict resolution | Deny overrides allow; all applicable mandatory constraints must pass; priority only orders evaluation/explanation and cannot override deny. |

## 7. Required contract tests — design only

- grant target XOR and exact target version resolution;
- subject/scope allowlists and fail-closed resolver behavior;
- no self-grant, no self-approval, separation-of-duties and delegated-scope boundaries;
- Pending grants confer no access;
- revoked/suspended/expired grants deny immediately at authorization boundary;
- policy version immutable after activation; assignment pins exact version;
- assignment does not itself grant a permission;
- invalid/unknown policy schema or evaluator error denies;
- global/module/resource scope matching and mismatch rejection;
- inclusive valid_from, exclusive valid_until, NULL end semantics;
- deny-overrides-allow across applicable policies;
- resource lifecycle/visibility and assignment constraints rechecked on protected commands;
- cache cannot preserve access after revocation, expiry, account/session disablement or policy withdrawal;
- domain workflow approval does not implicitly create IAM grants;
- exact replay is idempotent; conflicting operation replay is rejected.

These are future test cases, not executed tests.

## 8. Owner decision — IAM-02-OPEN-06 (2026-12-18)

The owner accepted Option A. `Superseded` prevents new assignments to that policy version while existing active assignments pinned to the exact version remain effective, subject to assignment state, scope, validity and request constraints. `Retired` immediately disables that policy version for all requests, including already-active assignments; authorization fails closed until each affected assignment is explicitly replaced with an eligible policy version or revoked. No automatic reassignment/version migration is permitted. Replacement is an explicit, separately authorized and audited IAM command.

IAM-02-OPEN-01..06 are Accepted at design level. TR-OPEN-004 is resolved at design level: service_principal is excluded pending an IAM-owned stable identity registry; scope kinds remain global/module/resource. ADR-010 capability/role matrix and EVT-OPEN-006 implementation boundary remain open. Contract tests are design-only and have not run. No DDL, SQL, migrations or runtime tests are authorized.

## 9. IAM-03 — credential rotation (accepted design baseline)

IAM-03-OPEN-01..05 were explicitly accepted by the owner on 2026-12-18 and are specified in IAM_CREDENTIAL_ROTATION_MODEL.md 0.2.0. LSM-XW-003 is addressed at design level, subject to cross-document reconciliation.

The accepted contract:
- Old compromised and new replacement credentials are separate aggregates and separate transitions: old Compromised → Revoked; new ∅ → PendingVerification. After successful external secret provisioning, both facts commit in one local IAM transaction and share operation_id/correlation_id; no distributed transaction is assumed.
- PendingVerification cannot authenticate. Proof-of-control is required for Active. Transient verification failure preserves state; definitive failure or challenge expiry revokes the new credential; retry uses a new aggregate.
- Rotation targets the exact compromised credential; sibling credentials are not automatically changed. Confirmed compromise rejects compromised credentials immediately and revokes all active sessions for the affected user; subsequent protected requests fail closed.
- Multiple Active credentials of the same kind are permitted; rotation changes only the exact credential identity.
- secret_ref remains an opaque external pointer. Secret material is excluded from IAM persistence, history, audit, logs and event payloads.

This acceptance does not select an identity provider or secret manager, define credential-kind allowlists/provider proof, assign retry/TTL values, infer a new event, close ADR-010's capability matrix, close EVT-OPEN-006 implementation evidence or resolve LDM-OPEN-011. IAM-03 future tests are specified in the linked model but have not been executed. No DDL, SQL, migrations or runtime implementation is authorized by this design decision.

## 10. P-05 — authorization boundary refinement

Owner accepted the common authorization contract (LSM-XW-021), option A. This section refines the already accepted IAM principles and does not approve the final ADR-010 permission matrix.

Every protected action is authorized server-side at the owning module boundary against principal, action/capability, exact resource, resource lifecycle and visibility, scope, grant/policy version and validity interval. Default deny applies; any applicable deny overrides allow; every mandatory constraint must pass. Cached decisions cannot override revocation, expiry, policy retirement or current resource eligibility.

Self-grant, self-escalation and self-approval are prohibited. Sensitive decisions require explicit separation-of-duties and conflict-of-interest checks; requester/beneficiary cannot approve their own privileged outcome. Emergency access is separate, time-bounded, step-up authenticated, reasoned, durably audited and subject to post-use review. Technical administration grants no implied domain authority.

Exact action-to-capability-to-role/scope mappings, delegation, provider/session/MFA details and policy evaluation configuration remain ADR-010 decisions. Existing IAM-02 owner decisions remain in force; this addendum does not close ADR-010, TR-OPEN-004 or EVT-OPEN-006. Tests remain design-only; no implementation or DDL is authorized.

## P-06 typed-reference decision alignment — 2026-12-18

TR-OPEN-004 owner decision is accepted: `service_principal` is not an active grant subject until an IAM-owned stable identity registry and resolver are approved. Scope taxonomy is exactly global/module/resource; organization/group/tenant scopes are excluded. This does not close ADR-010 exact action→capability→role/scope mapping, delegation/SoD/COI/emergency policy, or EVT-OPEN-006 synchronous enforcement implementation. No IAM physical structures or runtime authorization behavior are approved by this alignment.
