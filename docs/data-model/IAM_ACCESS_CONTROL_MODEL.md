# AZH — модель выдачи прав и назначения политик (IAM-02)

**Документ:** AZH-IAM-ACCESS-CONTROL-MODEL  
**Версия:** 0.1.0  
**Дата:** 2026-12-18  
**Статус:** Draft — proposal for owner decision; not approved for DDL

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

## 5. Scope model — candidate, not approved

- global: scope_ref MUST be NULL;
- module: scope_ref is a registered code from the approved 12-module registry;
- resource: scope_ref is a typed stable reference validated by a field-specific owner resolver.

Unknown scope kinds, malformed kind/ref pairs, unresolved resource refs and out-of-scope operations fail closed. Organization/group scope remains excluded (I-06 Deferred); no membership table or organization grant is introduced.

## 6. Unresolved owner decisions

| ID | Question | Proposed default |
|---|---|---|
| IAM-02-OPEN-01 | Must a grant and policy assignment pin an exact configuration version? | Yes. access_grant pins exact role/permission version; policy_assignment pins exact policy version. Changes require explicit new grant/assignment or migration command, never silent floating to latest. |
| IAM-02-OPEN-02 | Approve finite scope taxonomy? | global, module, resource; global has NULL ref, module uses registered module code, resource uses typed owner reference. Organization/group remains Deferred. |
| IAM-02-OPEN-03 | Approve validity semantics? | valid_from inclusive; valid_until exclusive; NULL valid_until means no scheduled end; expiry enforced synchronously by timestamp at every authorization request. |
| IAM-02-OPEN-04 | Does workflow approval create an IAM grant or policy assignment implicitly? | No. Only explicit IAM owner command creates/activates either. A domain approval can request an IAM operation only through a documented contract. |
| IAM-02-OPEN-05 | How are conflicting policies combined? | Deny overrides allow; all applicable mandatory constraints must pass; priority orders evaluation/explanation and cannot let lower-priority allow override a deny. |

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

## 8. Status

IAM-02 remains Draft pending owner decisions IAM-02-OPEN-01..05. Do not update canonical physical field contracts or mark LSM-XW-002 addressed until the owner confirms the semantics. No DDL, SQL, migrations or runtime tests are authorized.
