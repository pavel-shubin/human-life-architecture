# AZH — доменные процессы и последовательности

**Документ:** AZH-WORKFLOWS · **Версия:** 1.0.1 · **Дата:** 2026-12-17  
**Статус:** Архитектурная спецификация этапа 2.

## 1. Редакционный процесс

### 1.1 Состояния submission

| Состояние | Назначение | Допустимые следующие шаги |
|---|---|---|
| Draft | Авторский рабочий материал | Submit, Withdraw |
| Submitted | Зафиксирован snapshot версии | Triage, Withdraw до назначения |
| In Triage | Проверка комплектности и scope | In Review, Reject, Return to Author |
| In Review | Назначены редактор/рецензенты | Changes Requested, Approved, Reject, Withdraw по policy |
| Changes Requested | Автору направлены замечания | Resubmitted, Withdraw |
| Resubmitted | Новая версия подана, предыдущая сохранена | In Triage / In Review |
| Approved | Редакционное решение принято | Scheduled, Published, Withdraw before publish |
| Scheduled | Публикация запланирована | Published, Cancelled |
| Published | Публична конкретная версия | Corrected, Retracted, Unpublished |
| Corrected | Исправленная версия опубликована с историей | Published new version |
| Retracted | Отозвана с публичным уведомлением и историей | Терминальное состояние, кроме административной аннотации |
| Rejected | Отклонённое submission с причиной | Новое submission — новый цикл |
| Withdrawn | Отозвано до публикации | Новое submission — новый цикл |

Submission state, Content revision state и visibility policy — отдельные измерения, не один общий enum.

### 1.2 Полномочия и separation of duties

- Автор создаёт/редактирует Draft и отправляет submission.
- Редактор проводит triage, назначает рецензентов и принимает процедурные решения.
- Рецензент оставляет review по назначению, но не публикует.
- Уполномоченный редактор/главный редактор принимает Approved/Rejected согласно policy.
- Публикация — отдельная команда после проверки прав и условий; decision и snapshot версии обязательны.
- Технический администратор управляет инфраструктурой и аккаунтами, но не получает автоматически научные/редакционные полномочия.
- Emergency unpublish требует ограниченной привилегии, причины, audit event и последующего review.

### 1.3 Матрица полномочий (концептуальная)

| Действие | Автор | Рецензент | Редактор | Главный редактор | Системный администратор |
|---|---:|---:|---:|---:|---:|
| Создать/изменить собственный draft | Да | По назначению | Если назначен | Да | Нет по умолчанию |
| Отправить материал | Да | Нет | Да | Да | Нет |
| Назначить рецензента | Нет | Нет | Да | Да | Нет |
| Оставить review | Нет | Да | Если назначен | Да | Нет |
| Запросить изменения | Нет | Рекомендация | Да | Да | Нет |
| Решение о публикации | Нет | Нет | По делегированным полномочиям | Да | Нет |
| Выполнить публикацию | Нет | Нет | При явном permission | Да | Нет |
| Технические настройки | Нет | Нет | Нет | Ограниченно | Да |
| Назначить редакционные роли | Нет | Нет | Нет | По policy | Не автоматически |
| Emergency unpublish | Нет | Нет | Ограниченно | Да | Только техническое отключение сервиса |

Точная гранулярность permissions, делегирование, конфликты интересов, анонимность рецензирования, emergency access и MFA/step-up уточняются до реализации модулей Identity & Access / Editorial Workflow.

**IAM-02 owner decision (2026-12-18):** одобрение/отклонение доменной заявки (включая editorial, import или scientific workflow) не создаёт IAM grant или policy assignment автоматически. Если результат workflow требует изменения прав, owning module отправляет отдельный документированный запрос в Identity & Access; IAM проверяет actor capability, target version, scope, validity и separation-of-duties, затем выполняет собственную команду и аудит. Direct grants и policy assignments — разные операции. Применяются exact version pinning, scopes global/module/resource, valid_from inclusive, valid_until exclusive и deny-overrides-allow.

### 1.4 Последовательность публикации

~~~mermaid
sequenceDiagram
  participant A as Author
  participant EW as Editorial Workflow
  participant ID as Identity and Access
  participant CM as Content Management
  participant AUD as Audit
  participant PUB as Public Read Model
  A->>EW: Submit revision ID
  EW->>ID: Authorize submit
  EW->>CM: Freeze submitted revision
  EW->>EW: Triage, assign, collect reviews
  EW->>ID: Authorize editorial decision
  EW->>EW: Record decision and rationale
  EW->>CM: Publish approved revision through owner command
  EW->>AUD: Append decision and publication event
  EW->>PUB: Trigger public projection update
~~~

Публичная проекция обновляется только после фиксации решения. Если обновление проекции не удалось, задача повторяется идемпотентно; публичный слой не показывает частичный набор.

## 2. ZIP-импорт

### 2.1 Состояния import job

Received → Quarantined → Inspecting → Validating → Staged → Preview Ready → Awaiting Approval → Applying → Applied → Reported.

Альтернативы: Rejected, Failed (retryable), Failed (terminal), Cancelled, Needs Reconciliation.

### 2.2 Обязательные контроли

- Карантин до обработки содержимого.
- Лимиты размера архива, числа записей, глубины вложенности, коэффициента распаковки, распакованного размера и времени.
- Запрет path traversal, абсолютных путей, symlink/hardlink escape и специальных файлов.
- Проверка MIME/расширения/кодировки и manifest; содержимое недоверенное.
- Malware scanning — дополнительный контроль; отсутствие сканера не означает автоматическое признание безопасным.
- Staging изолирован от канонических записей.
- Preview показывает create/update/skip/conflict/duplicate counts, errors и warnings.
- Apply требует явного подтверждения уполномоченного пользователя.
- Fingerprint/import identity предотвращает повторное применение без reconciliation.
- Apply вызывает команды модулей-владельцев; importer не пишет напрямую в их таблицы.
- Применённые изменения связаны с import job и provenance.

### 2.3 Commit boundary и восстановление

До commit boundary все изменения остаются staging и могут быть удалены без изменения канонических данных. Применение использует идемпотентные доменные операции и журнал результата. Частичный процесс переходит в Needs Reconciliation; повтор запускает только неподтверждённые операции по operation ID. Глобальная транзакция через модули не предполагается. Используются orchestration, idempotency keys и compensating actions там, где они семантически безопасны. Rollback не удаляет audit trail. Необратимые merge/retire требуют отдельного подтверждения. Итоговый отчёт содержит applied/skipped/failed/conflicted, warnings, entity mapping и provenance.

### 2.4 Последовательность импорта

~~~mermaid
sequenceDiagram
  participant U as Operator
  participant IM as Import
  participant Q as Quarantine
  participant ST as Staging
  participant OWN as Owning Modules
  participant AUD as Audit
  U->>IM: Upload archive
  IM->>Q: Store package and fingerprint
  IM->>IM: Inspect paths, limits and manifest
  IM->>ST: Parse and validate
  IM-->>U: Preview and conflict report
  U->>IM: Explicit approval
  IM->>OWN: Apply idempotent domain commands
  OWN->>AUD: Record changes and provenance
  IM->>AUD: Record import outcome
  IM-->>U: Final report
~~~

Импорт не публикует контент самостоятельно. Материалы создаются как черновые/непубличные, если отдельное редакционное решение не разрешает публикацию.

## 3. Граф и отношения

- Режимы обычный, дискуссионный и доказательный — проекции одной канонической модели.
- Фильтры девяти типов узлов независимы; фильтры групп/типов отношений и эпистемических признаков не меняют данные.
- Graph & Relations валидирует relation type и endpoint types.
- Изменение отношения вызывает owning module command и авторизацию; UI не редактирует projection.
- Для опубликованной интерпретационной связи доступны rationale/provenance и источник, если применимо.
- Альтернативное list/table view обеспечивает доступность и доступ к тем же объектам.
- Большие графы используют pagination/windowing/query limits; пороги задаются после baseline.

## 4. Поиск и индексация

Search & Discovery владеет только индексом. Каждое изменение содержит entity ID, revision/version, visibility, ACL scope и operation ID.

- Индексация после commit канонической операции.
- Повтор индексации версии идемпотентен.
- Out-of-order update не перезаписывает более новую версию.
- Unpublish/delete/permission change инициирует invalidation/deindex.
- Search results, snippets, autocomplete и facets применяют visibility/ACL.
- Неопределённость прав трактуется fail-closed.
- Полная переиндексация восстанавливает индекс из канонических данных.
- Ошибки индексирования видимы операторам и повторяемы.

~~~mermaid
sequenceDiagram
  participant OWN as Domain Owner
  participant JOB as Change Job or Outbox
  participant IDX as Search Indexer
  participant ACL as Access Policy
  participant API as Search Query
  OWN->>JOB: Commit version and change record
  JOB->>IDX: Deliver idempotent index command
  IDX->>IDX: Compare version and update projection
  API->>ACL: Resolve visibility and permissions
  API->>IDX: Query permitted scope
  IDX-->>API: Ranked candidates
  API->>API: Final visibility filter
  API-->>API: Return results and facets
~~~

Outbox/job — предлагаемый механизм доставки, не выбранная технология.

## 5. ИИ-помощник

- Пользователь инициирует конкретный сценарий.
- AI Assistance получает минимальный контекст через application ports с permissions пользователя.
- Внешняя передача выключена по умолчанию; provider/scenario/data class должны быть allowlisted.
- Retrieved content и ответы внешних сервисов — недоверенные данные; prompt injection не меняет policy/permissions.
- AI output создаёт Suggestion, а не меняет каноническую запись.
- Пользователь видит provenance, diff и ограничения; принимает/отклоняет.
- Принятие повторно авторизуется и вызывает обычную команду owning module.
- ИИ не имеет прямого DB access, не назначает роли, не выполняет merge и не публикует автономно.

~~~mermaid
sequenceDiagram
  participant U as User
  participant AI as AI Assistance
  participant ACL as Identity and Access
  participant DOM as Domain Modules
  participant EXT as Approved Provider
  participant AUD as Audit
  U->>AI: Request assistance
  AI->>ACL: Authorize and resolve data classes
  AI->>DOM: Fetch minimal permitted context
  opt Allowlisted external scenario
    AI->>EXT: Send minimized approved context
    EXT-->>AI: Untrusted model output
  end
  AI->>AI: Validate and create suggestion
  AI-->>U: Suggestion, provenance and limitations
  U->>AI: Accept or reject
  AI->>ACL: Re-authorize acceptance
  AI->>DOM: Execute normal domain command
  AI->>AUD: Record suggestion and human decision
~~~

## 6. Проекции и согласованность

Каноническая запись фиксируется owning module. Public read model, HTML rendering, graph projection и search index являются перестраиваемыми. Проекции содержат source revision/version и timestamp; отставание наблюдаемо. Ошибка проекции не отменяет каноническую транзакцию, но должна быть видима и повторяема. Public Experience использует только опубликованные проекции.


## 1.5 Appeal, conflict of interest and reviewer confidentiality

- Rejected submissions may have one appeal route where policy permits. Appeal is a separate record with appellant, grounds, timestamp and evidence; it is reviewed by a person not responsible for the original decision where practicable.
- Appeal outcomes are Uphold, Reopen Review or Remand. An appeal does not itself publish content.
- Conflict-of-interest declarations are required from assigned reviewers and decision-makers before access/decision. A declared conflict blocks assignment or requires an explicitly audited exception by an authorized editor.
- Reviewer identity and confidential comments are visible only to roles allowed by the configured review model. Public Experience never exposes them.
- Review model (single-blind/double-blind/open) remains a policy parameter to be chosen before Editorial Workflow implementation; this document does not silently select one.
- Publication snapshot records exact content revision, linked scientific records/relations versions, editorial decision, publication timestamp and visibility policy. A later correction creates a new snapshot; it does not rewrite the historical publication.
- Retraction preserves a public notice and historical traceability subject to legal/privacy constraints. Emergency unpublish may immediately suppress public projection, but requires reason, actor, timestamp and subsequent editorial review.
