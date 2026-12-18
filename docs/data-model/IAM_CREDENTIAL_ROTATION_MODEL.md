# HLA — модель ротации учётных данных (IAM-03)

**Документ:** HLA-IAM-CREDENTIAL-ROTATION-MODEL  
**Версия:** 0.2.0  
**Дата:** 2026-12-18  
**Статус:** Accepted design baseline — IAM-03 owner decisions accepted; not approved for DDL

## 1. Назначение и границы

Документ уточняет lifecycle и orchestration ротации iam.credential_reference, прежде всего при компрометации. Он устраняет смешение двух агрегатов в одном переходе, зафиксированное в LSM-XW-003.

Это проектный контракт. Здесь не выбираются identity provider, конкретный secret manager, credential-kind allowlist, криптографические протоколы, сроки хранения или схема физической реализации. ADR-010 и LDM-OPEN-011 остаются отдельными gates.

## 2. Базовые security-инварианты

1. secret_ref — только непрозрачная ссылка на секрет во внешнем secret manager. Секреты, токены, private keys, recovery/one-time codes и provider responses с секретным материалом запрещены в IAM-таблицах, transition snapshots, audit records, logs и event payloads.
2. Compromised немедленно означает «не использовать для аутентификации». Переход в Revoked фиксирует окончательное закрытие; он не должен быть моментом, когда система впервые прекращает принимать скомпрометированный credential.
3. Старый и новый credential_reference — разные агрегаты. Нельзя моделировать их изменение одной строкой rotate в iam.state_transition.
4. Старый credential: Compromised → Revoked отдельным переходом revoke_compromised. Новый credential: ∅ → PendingVerification отдельным register. Только отдельный verify с доказательством контроля переводит новый credential PendingVerification → Active.
5. Компрометированный credential не возвращается в Active. Повторная попытка выдачи/регистрации создаёт новую credential identity, а не переоткрывает старую.
6. Transition history и audit содержат только минимальные несекретные сведения и стабильные ссылки. Не копировать секрет или его производные, позволяющие восстановление.

## 3. Предлагаемый rotation flow (owner review)

Для ротации скомпрометированного credential предлагается следующий порядок:

1. IAM принимает авторизованную idempotent-команду с целевым old_credential_ref, новым credential kind/provider intent и operation identity. Старый агрегат обязан быть в состоянии Compromised; произвольный активный credential нельзя подменить этим compromised-rotation workflow.
2. Identity/provider adapter создаёт новый секрет во внешнем secret manager и возвращает только opaque secret_ref. Эта внешняя операция обязана быть идемпотентной по operation identity либо иметь безопасную reconciliation-команду. Сам секрет не проходит через IAM persistence/audit.
3. После получения валидного secret_ref IAM выполняет локальную транзакцию владельца: (a) старый credential Compromised → Revoked с revoke_compromised; (b) создаёт новый credential aggregate в PendingVerification с register. Оба transition факта относятся к одному rotation command и связаны общим operation_id и correlation_id; каждая запись сохраняет собственный aggregate_ref/version/transition_code. Никакой distributed transaction с secret manager не предполагается.
4. Новый credential остаётся неактивным до credential-kind-specific proof-of-control. Успешная проверка — отдельная команда verify и переход PendingVerification → Active. Промежуточная неудачная попытка сама по себе не меняет lifecycle state. При окончательном отказе provider/proof или истечении verification challenge credential переводится PendingVerification → Revoked с reason code; повторная регистрация создаёт новый aggregate. Конкретные лимиты попыток и сроки challenge остаются provider-specific и не выдумываются.
5. Если внешнее provision завершилось, но локальная транзакция IAM не состоялась, операция должна быть безопасно повторена/reconciled; orphaned secret cleanup — только через документированный secret-manager contract. Не объявлять операцию завершённой по одному успешному внешнему вызову.

Порядок, локальная атомарность двух owner-local transitions и механизм idempotent external provisioning — предложения, требующие явного принятия владельцем. Секретный материал не может использоваться как idempotency key.

## 4. Пять предложений владельцу

| ID | Предложение | Рекомендуемое правило |
|---|---|---|
| IAM-03-OPEN-01 | Атомарность старого и нового агрегатов | После успешного внешнего provision одной локальной IAM-транзакцией фиксировать старый Compromised → Revoked и новый ∅ → PendingVerification; если транзакция не состоялась, повторять/reconcile по стабильному operation identity. Это локальная multi-aggregate transaction одного владельца, не distributed transaction. |
| IAM-03-OPEN-02 | Проверка нового credential | Новый credential остаётся PendingVerification и не принимается для входа до proof-of-control, определённого для его credential kind. Успех — verify → Active; промежуточная ошибка не меняет lifecycle state, а окончательный отказ/истечение challenge закрывает агрегат переходом PendingVerification → Revoked. Повтор требует новой credential identity. |
| IAM-03-OPEN-03 | Область воздействия compromise | Ротация адресует конкретный old_credential_ref. Другие credential references пользователя автоматически не удаляются и не объявляются скомпрометированными без отдельного сигнала/решения. Все compromised credentials немедленно исключаются из аутентификации. |
| IAM-03-OPEN-04 | Активные сессии пользователя | При подтверждённой компрометации одного credential отозвать все активные сессии пользователя (fail-closed); последующая аутентификация требует нового Active credential. Это security-first предложение; требуется owner approval, поскольку текущая session model не связывает сессию с credential reference. |
| IAM-03-OPEN-05 | Множественность credential kind | Не вводить предположение «один Active credential на пользователя и kind». Несколько credential references одного kind допустимы; ротация меняет только явно указанный агрегат. Credential-kind allowlist и provider-specific proof остаются отдельным контрактом до выбора identity provider. |

## 5. Неутверждённые детали и ограничения

- Exact credential-kind allowlist and per-kind proof-of-control.
- Secret-manager provisioning, idempotency, versioning, orphan cleanup and outage/reconciliation contract.
- Whether pending verification can expire and exact timeout/retry/terminal semantics.
- Session-to-credential provenance: current session model does not identify which credential established the session. The proposed revoke-all-sessions rule avoids pretending that this linkage exists.
- Whether account-level recovery/notification is required after compromise.
- Privacy/legal retention and erasure remain Deferred under LDM-OPEN-011.
- No event is implied by a lifecycle transition. Credential-related event schemas/consumers require EVT review; secrets are always excluded.

## 6. Future contract-test criteria (not executed)

- Compromised credential is rejected immediately, before the final Revoked transition.
- revoke_compromised accepts only Compromised → Revoked; no transition returns it to Active.
- New credential registration creates a distinct aggregate and PendingVerification state.
- The old and new transitions are independently addressable and correlated to the same rotation command; they never collapse into one cross-aggregate transition.
- Failure/replay around secret provisioning and IAM local transaction cannot create two active replacement credentials or silently lose the rotation operation.
- Pending credential cannot authenticate; only valid proof-of-control permits verify → Active; definitive verification failure/challenge expiry closes PendingVerification → Revoked, and retry uses a new aggregate.
- No secret bytes or secret-bearing response appear in database/history/audit/log/event snapshots.
- If IAM-03-OPEN-04 is accepted, compromise revokes every active session for the affected user; all subsequent protected requests fail closed.
- If IAM-03-OPEN-05 is accepted, multiple active credentials of one kind are supported and rotating one does not mutate sibling credentials.
- Exact replay returns prior outcome; same operation identity with conflicting payload is rejected.

## 7. Status

IAM-03-OPEN-01..05 are Accepted by owner on 2026-12-18. LSM-XW-003 is addressed at design level subject to cross-document reconciliation. No SQL, DDL, migrations, runtime code or tests are authorized or claimed.


## 8. Owner decisions — IAM-03 accepted (2026-12-18)

The owner explicitly accepted all five proposed IAM-03 decisions. This is an accepted design contract; it does not authorize DDL, migrations, runtime implementation or claim test execution.

| Decision | Accepted rule |
|---|---|
| IAM-03-OPEN-01 — atomicity | After successful external secret provisioning, one local IAM transaction records two separate owner-local transitions: old credential `Compromised → Revoked` and new credential `∅ → PendingVerification`. Both share `operation_id` and `correlation_id`; they remain separate aggregate facts. No distributed transaction is assumed. |
| IAM-03-OPEN-02 — verification | `PendingVerification` cannot authenticate. Successful proof-of-control transitions it to `Active`. A transient verification failure does not change lifecycle state. Definitive provider/proof failure or challenge expiry transitions it to `Revoked` with a reason code. A retry creates a new credential aggregate. Retry limits and challenge TTL remain provider-specific. |
| IAM-03-OPEN-03 — compromise scope | Rotation targets the exact compromised credential. Sibling credentials are not automatically changed or classified as compromised without a separate signal/decision. Every credential already in `Compromised` is immediately rejected for authentication. |
| IAM-03-OPEN-04 — sessions | Confirmed compromise revokes all active sessions belonging to the affected user. Subsequent protected requests fail closed; re-authentication requires an eligible Active credential. This rule does not pretend that sessions are linked to individual credentials. |
| IAM-03-OPEN-05 — multiplicity | Multiple Active credentials of the same kind are permitted. Rotation is addressed by exact credential ID and does not mutate sibling credentials. |

### Preserved boundaries

- `secret_ref` remains an opaque pointer to external secret storage. Secret material and secret-bearing provider responses are prohibited from IAM persistence, transition snapshots, audit, logs and event payloads.
- External secret provisioning is idempotent by stable operation identity or safely reconcilable. If provisioning succeeds but the local IAM transaction fails, retry/reconciliation is required; orphan cleanup depends on a separately documented provider contract.
- The old credential must already be `Compromised` for this compromised-rotation flow. Compromise immediately blocks authentication, before the final `Revoked` transition.
- No additional event type is inferred from these decisions. Session revocation is synchronously enforced at the IAM authorization/session boundary; asynchronous downstream invalidation, if any, does not replace that enforcement.
- Exact credential-kind allowlist, provider proof protocol, secret-manager contract, retry/TTL values, ADR-010 capability matrix, TR-OPEN-004 service-principal identity, EVT-OPEN-006 cache/event boundary and LDM-OPEN-011 privacy/legal retention remain separate work items.

### Future contract tests — specified, not executed

1. The old and new credential transitions commit together in one local IAM transaction or neither commits; they remain independently addressable and share operation/correlation identity.
2. A failed local transaction after external provisioning is safely replayable/reconcilable without duplicate active replacement credentials or lost operation state.
3. Compromised credentials are rejected immediately; only Compromised→Revoked is allowed for final compromised closure.
4. PendingVerification never authenticates; valid proof alone permits Active; transient failures preserve state; definitive failure/expiry revokes with reason; retry uses a new aggregate.
5. Compromise revokes all active sessions for the affected user and subsequent protected requests fail closed.
6. Multiple Active credentials of one kind are supported; rotating one exact ID does not mutate siblings.
7. Secret material never appears in database, history, audit, logs or event payloads.
8. Idempotent replay returns the prior outcome; conflicting payload under the same operation identity is rejected.

**Disposition:** IAM-03-OPEN-01..05 — Accepted by owner. LSM-XW-003 — Addressed at design level, subject to cross-document reconciliation.
