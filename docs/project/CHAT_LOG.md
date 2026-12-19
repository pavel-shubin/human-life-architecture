# HLA — журнал проектных обсуждений

**Назначение:** фиксировать содержательные обмены, которые влияют на требования, решения, ход работ и приёмку HLA.

## 2026-12-17 — Создание репозитория

- Пользователь подтвердил создание приватного GitLab-репозитория.
- Пользователь предоставил URL: https://gitlab.com/pavel-shubin/human-life-architecture.
- Подтверждённая фактическая конфигурация: путь pavel-shubin/human-life-architecture, Private, default branch main.
- Согласованное имя проекта в GitLab отличается от первоначального предложения hla; фактическое имя сохранено без переименования.

## 2026-12-17 — Протокол перехода между чатами

- Пользователь утвердил порядок начала нового чата: проверить HANDOFF.md и PROJECT_STATE.md, сверить этап и ближайшие задачи, открывать только относящиеся к работе спецификации.
- Пользователь установил правила работы в ходе сессии: фиксировать изменения в проекте, проверять результаты, документировать решения и дефекты, не пересказывать историю заново.
- Пользователь установил порядок завершения сессии: обновить состояние проекта, зафиксировать выполненное и проверенное, записать незавершённые задачи, обновить краткий HANDOFF.md.
- Решение отражено в документации проекта и является обязательным рабочим протоколом.

## 2026-12-17 — Архив прототипа получен и импортирован

- Пользователь прикрепил `arkhitektura-chelovecheskoy-zhizni-preview-v0.6.1(2).zip`. Проверены целостность ZIP, состав, пути, контрольная сумма и синтаксис JavaScript: ZIP исправен; 29 записей, 20 файлов, 373 373 байта; 9 JS-файлов прошли `node --check`.
- Оригинальный ZIP загружен в корень GitLab-репозитория; наличие подтверждено через GitLab API.
- Пользователь клонировал репозиторий, поместил распакованные исходники в `prototype/v0.6.1/`, создал коммит `755612d` и успешно отправил его в `main`.
- GitLab Repository Tree после push подтвердил ожидаемую структуру и 19 tracked file blobs в `prototype/v0.6.1/`. Полное побайтовое сравнение с архивом не выполнялось.
- Импорт дерева исходников подтверждён; интерактивная проверка и приёмка этапа 1 не завершены.

## Правило ведения

Фиксировать проектно значимые сообщения пользователя и ответы/действия ассистента с датой, кратким содержанием и ссылками на соответствующие решения или артефакты. Не включать посторонние беседы. При подготовке handoff проверять, что важные решения и открытые вопросы отражены в регистрах.


## 2026-12-17 — Результаты ручного прогона и функциональный дефект

- Пользователь подтвердил успешный локальный запуск `v0.6.1` и работу основных элементов интерфейса: меню, темы, каталога/книги, карточек авторов, настроек чтения, редактора, клавиатурной навигации и адаптивности.
- Пользователь отдельно сообщил, что карта знаний, образовательные маршруты и исследования показывают только визуал, но не выполняют функции.
- Зафиксировано как открытый функциональный дефект/недостаток реализации. Необходимо уточнить конкретные действия в каждом разделе и сопоставить с кодом и README.
- Этап 1 не принят и остаётся In Progress.


## 2026-12-17 — Классификация трёх визуальных заглушек

- После сообщения пользователя выполнена сверка исходного кода `prototype/v0.6.1/src/ui/renderers.js`.
- Подтверждено, что карта знаний и образовательные маршруты явно показывают уведомления о будущей реализации/наполнении, а раздел исследований состоит из статических карточек.
- Классификация: Planned / scope gap, а не поломка ранее реализованных функций. Это решение отражено в PROJECT_STATE.md и HANDOFF.md.


## 2026-12-17 — Уточнение проверки навигации статей

- Пользователь подтвердил, что все четыре перехода в первой главе открывают одну и ту же статью, хотя сами переходы срабатывают.
- Ранее зафиксированное наблюдение о работоспособности переходов уточнено: правильность целевого содержимого не была проверена. Дефект маршрутизации/выбора статьи подтверждён.
- Следующий шаг: локализовать обработчик выбора статьи, зафиксировать evidence и критерии исправления; этап 1 не закрывать.


## 2026-12-17 — Реестр дефектов, рисков и дальнейший порядок

- Пользователь подтвердил, что все четыре статьи первой главы открывают одну и ту же статью. Это внесено как HLA-DEF-001, подтверждённый функциональный дефект.
- По трём визуальным разделам установлено: карта знаний, образовательные маршруты и исследования являются Planned scope gaps в прототипе v0.6.1, а не поломкой существовавших функций.
- Пользователь поручил завершить аудит без исправления прототипа на этой стадии и сохранить записи в Markdown для передачи между чатами.
- Создан единый реестр `docs/audit/DEFECT_REGISTER.md`; обновлены PROJECT_STATE.md, HANDOFF.md, BACKLOG.md, AUDIT_REPORT.md, AUDIT_REPORT_SUMMARY.md и журналы.
- Все записи предназначены для чтения в новом чате через обязательный протокол HANDOFF.md → PROJECT_STATE.md → релевантные спецификации.
- Этап 1 не принят; остаются security/accessibility/round-trip проверки, baseline и явная приёмка.

## 2026-12-17 — Результаты заключительных проверок и подготовка приёмки

- Пользователь сообщил: безопасность — Успешно; доступность — Успешно; сохранение и экспорт — Успешно.
- Пользователь поручил продолжить аудит, обновить Markdown-документы и подготовить приёмку этапа 1.
- Результаты зафиксированы как пользовательские результаты ручной проверки, без расширения утверждения до независимого penetration test или формальной WCAG-сертификации.
- Подготовлен пакет `docs/audit/STAGE_01_ACCEPTANCE.md`; этап переведён в Ready for owner acceptance, ожидается явное решение владельца.
- Подтверждённый дефект навигации статей и три Planned scope gaps остаются зарегистрированными и не считаются исправленными.

## 2026-12-17 — Владелец принял этап 1

Пользователь явно подтвердил приёмку: «Принимаю этап 1». Решение принято как закрытие аудита с зафиксированными ограничениями, не как подтверждение исправления дефектов прототипа. По утверждённому порядку активирован этап 2 «Архитектурная спецификация». Пользователь запросил полный план и сводку текущей реализации; подготовлена сверка ROADMAP, PROJECT_STATE, BACKLOG и дерева GitLab.


## 2026-12-17 — Указание владельца по результату этапа 2

Владелец подтвердил ожидаемый результат следующей работы: полная архитектурная спецификация HLA с диаграммами, границами модулей, потоками данных, требованиями и ADR; программирование до завершения архитектурного проектирования не начинать. Подготовлен первый пакет draft-документов в `docs/architecture/`. Статус этапа 2 остаётся In Progress до аудита и явной приёмки.


## 2026-12-17 — Архитектурный аудит и подготовка решений владельца

По указанию владельца проведён аудит первого комплекта архитектурной спецификации. Результат: draft не принят; созданы ARCHITECTURE_AUDIT.md (ARCH-FND-001..011), OWNER_DECISIONS.md (DEC-01..DEC-12), MODULE_CONTRACTS.md и proposed ADR-016. Владелец должен рассмотреть границы модулей, ownership, семантику графа, deployment/network mode, канонический контент, редакционные permissions, методику SLO/RPO/RTO, accessibility и AI governance. Исправления документации внесены; все целевые файлы повторно прочитаны из GitLab. Программирование не начиналось.


## 2026-12-17 — Архитектурный аудит и DEC-01..DEC-12

Владелец подтвердил ожидаемый результат: архитектурная спецификация, диаграммы, границы модулей, потоки данных, требования и ADR; программирование отложено до приёмки архитектуры. Выполнен первичный аудит draft, создан `ARCHITECTURE_AUDIT.md` с findings ARCH-FND-001..011, `MODULE_CONTRACTS.md` с предлагаемыми контрактами 12 модулей и `OWNER_DECISIONS.md` с DEC-01..DEC-12. Все предложения ожидают явного решения. Этап 2 не принят.


## 2026-12-17 — Владелец принял DEC-01..DEC-12

Пользователь подтвердил: «Всё принимаю». Все двенадцать архитектурных решений приняты. По DEC-05 целевая модель HLA — публичная научно-образовательная платформа (вариант C) с защищёнными административной и редакционной зонами; на этапе разработки и ранней эксплуатации допустимо локальное размещение. Локальный режим не меняет целевую модель и не открывается в Интернет по умолчанию.

Решения отражены в OWNER_DECISIONS.md и ADR/README.md; обновлены архитектурная спецификация, требования, трассировка, module contracts и отчёт аудита. ADR-016 принят. Технические детали, отложенные решениями до проверок (технологический стек, формат контента, поисковый движок, provider, численные SLO/RPO/RTO), не объявляются утверждёнными. Этап 2 остаётся In Progress; ARCH-FND-001..011 требуют исправления и повторной проверки; программирование не начинать.


## 2026-12-17 — Завершение архитектурной спецификации и повторный аудит

По поручению владельца завершена документальная проработка архитектуры HLA с учётом DEC-01..DEC-12. Созданы DOMAIN_MODEL.md, WORKFLOWS.md, SECURITY_DEPLOYMENT.md, QUALITY_AND_ACCEPTANCE.md; детализированы MODULE_CONTRACTS.md; обновлены ARCHITECTURE_SPECIFICATION.md, REQUIREMENTS.md, TRACEABILITY.md и ADR/README.md. Архитектура включает 12 принятых модулей, 25 FR, 20 NFR, концептуальную ER-модель, редакционные и импортные процессы, search/graph/AI flows, deployment profiles и trust-boundary diagram.

Повторный документарный аудит зафиксирован в ARCHITECTURE_AUDIT.md. Все 11 findings получили disposition с разграничением архитектурного закрытия и runtime-проверок будущих этапов. Подготовлен STAGE_02_ACCEPTANCE.md со статусом Ready for owner acceptance. Этап 2 не принят автоматически; требуется явное решение владельца. Программирование и этап 3 не начинать до приёмки.


## 2026-12-17 — Приёмка этапа 2 и запуск этапа 3

Владелец подтвердил приёмку этапа 2: «Да, принимаю». Приёмка зафиксирована в `docs/architecture/STAGE_02_ACCEPTANCE.md`; этап 2 получил статус Accepted. По утверждённому протоколу автоматически активирован этап 3 «Модель данных». Пользователь запросил план дальнейших работ. Следующий цикл: инвентаризация домена → логическая ER-модель → физическая модель-кандидат → ownership и контракты модулей → целостность, индексы, версии и provenance → сравнение формата канонического контента → миграции и тестовый дизайн → аудит, отчёт и приёмка. Production implementation не начинать до завершения проектирования и проверок.


## 2026-12-17 — Начало каталога доменных сущностей этапа 3

Владелец подтвердил направление работы: первым практическим шагом этапа 3 должен стать полный каталог доменных сущностей до проектирования таблиц. Создан `docs/data-model/ENTITY_CATALOG.md` (0.1.0 Draft) на основании принятых архитектурных документов. Каталог охватывает канонические типы узлов и предметные записи всех 12 модулей, отделяет value objects/справочники/проекции и отмечает неподтверждённые области. Следующий шаг — проверка полноты против FR/NFR и module contracts, уточнение владения и агрегатов, затем логическая модель.


## 2026-12-17 — Проверка полноты каталога и владения сущностями

Владелец указал следующий шаг: проверить каталог по всем 25 функциональным и 20 нефункциональным требованиям, сверить ownership с контрактами 12 модулей и после этого переходить к логической ER-модели. Выполнена документарная сверка актуальных документов GitLab. Результат сохранён в `docs/data-model/DATA_MODEL_AUDIT.md` (0.1.0 Draft): FR — 17 Covered / 8 Partial; NFR — 7 Covered / 6 Partial / 7 Cross-cutting. Зафиксированы DM-AUD-001..008. Логическая ER-модель отложена до исправления каталога и повторной проверки; не создавать SQL/миграции и не начинать production implementation.

## 2026-12-17 — Устранение замечаний каталога и переход к логической модели

По поручению владельца устранены DM-AUD-001..008. Каталог `ENTITY_CATALOG.md` зафиксирован как 1.0.0 Baseline после повторной сверки: 25/25 FR Covered, 20/20 NFR учтены, ownership 12/12 модулей Pass. Все 101 каталожная запись классифицированы K/D/V/R/P; duplicate IDs = 0; O-03 удалён. `MODULE_CONTRACTS.md` обновлён до 1.0.1 для синхронизации Source identity/profile, relation taxonomy и delegated governance.

Создан `docs/data-model/LOGICAL_DATA_MODEL.md` 0.1.0 Draft с aggregate boundaries, cardinalities, three Mermaid ER diagrams, cross-module reference rules, identity/integrity, versioning, provenance/audit, visibility/ACL and transaction boundaries. Логическая модель пока не принята; следующие задачи — проверка против module contracts/FR/NFR, LDM-OPEN-001..013, logical model audit. Физическую модель/DDL/миграции не начинать до завершения логического аудита.

### Контрольная проверка read-back — 2026-12-17

Read-back 10/10 целевых документов из GitLab main подтверждён. ENTITY_CATALOG 1.0.0: 101 классифицированная строка, duplicate IDs 0, 13 таблиц с Class, O-03 отсутствует. DATA_MODEL_AUDIT 0.2.0 Passed. MODULE_CONTRACTS 1.0.1. LOGICAL_DATA_MODEL 0.1.0 Draft содержит 13 разделов, 3 Mermaid ER diagrams и 13 LDM-OPEN вопросов. Логическая модель требует дальнейшего аудита; физическая схема/DDL/миграции не создавались.

## 2026-12-17 — Запрос аудита логической модели и подготовки приёмки

Пользователь поручил проверить все связи и кардинальности LOGICAL_DATA_MODEL.md, разрешить открытые вопросы, сверить модель с 12 контрактами и требованиями, подготовить словарь данных и пакет приёмки. Выполнена документарная сверка; созданы LOGICAL_MODEL_AUDIT.md 0.2.0, DATA_DICTIONARY.md 0.1.0, LOGICAL_MODEL_ACCEPTANCE.md 0.2.0; LOGICAL_DATA_MODEL.md обновлён до 0.2.0 с корректировками и ER views. Итог Conditional Pass. Три предметных решения вынесены на подтверждение владельца: LDM-OPEN-001/003/013. Физическая модель/DDL/миграции не создавались.


## 2026-12-17 — Подтверждение решений и готовность логической модели к приёмке

Пользователь подтвердил все три решения: Claim XOR Hypothesis для K-04; ordered Argument Components с Premise/Conclusion и Evidence–Claim Association; одна Evidence Record как assessable unit с ordered components и явным assessment scope. Решения зафиксированы в GitLab.

Обновлены LOGICAL_DATA_MODEL 0.3.0, DATA_DICTIONARY 0.2.0, LOGICAL_MODEL_AUDIT 0.3.0 и LOGICAL_MODEL_ACCEPTANCE 0.3.0. Повторный документарный аудит Passed: 12/12 module boundaries, 25/25 FR, 20/20 NFR; девять типов узлов и восемь групп отношений сохранены. LDM-OPEN-011 privacy/legal gate остаётся отложенным. Пакет готов к явной приёмке владельцем, но не принят; этап 3 остаётся In Progress. Физическая модель/SQL/DDL/миграции не создавались.


## 2026-12-17 — Приёмка логической модели и начало физического моделирования

Пользователь явно принял LOGICAL_DATA_MODEL 0.3.0 и разрешил создание физической модели. LOGICAL_MODEL_ACCEPTANCE 0.4.0 фиксирует Accepted. Созданы PHYSICAL_DATA_MODEL 0.1.0 и PHYSICAL_MODEL_AUDIT 0.1.0 Draft. PostgreSQL остаётся кандидатом (ADR-009 Open). Этап 3 продолжается; требуется разрешить PM-AUD-001..012, подготовить физический словарь и mapping 101 catalog entries. SQL/DDL/миграции не создавались.


## 2026-12-17 — Продолжение физической модели: словарь и mapping

Пользователь подтвердил продолжение этапа 3 по шести направлениям и запрет на SQL/DDL/миграции до проверки физической модели. Создан PHYSICAL_DATA_DICTIONARY.md 0.1.0 Draft с типовым профилем, mapping всех 101 записей каталога, критическими field contracts, typed reference families и delete/update/version policy. В ходе mapping найден пропуск M-10 Import Report; кандидатная ingest.import_report добавлена в PHYSICAL_DATA_MODEL.md 0.2.0. PHYSICAL_MODEL_AUDIT.md обновлён до 0.2.0. PM-AUD-004 закрыт только на уровне наличия mapping; ряд критических замечаний частично проработан, остальные остаются открытыми/deferred. Этап 3 In Progress; DDL и миграции не создавались.


## 2026-12-17 — Физическая матрица целостности и трассировка требований

Продолжена работа по этапу 3 без перехода к SQL/DDL. Созданы PHYSICAL_TRACEABILITY.md 0.1.0 (25 FR + 20 NFR), PHYSICAL_INTEGRITY_MATRIX.md 0.1.0 (FK actions/deferrability/composite ownership/typed resolvers) и PHYSICAL_ER_VIEWS.md 0.1.0 (Mermaid source, index-to-query map). Аудит PM-AUD-007 закрыт на уровне документарной трассировки; PM-AUD-006/008/012 частично адресованы. Mermaid renderer и runtime/database tests не запускались. Этап 3 остаётся In Progress.


## 2026-12-17 — Третий цикл физической модели

Подготовлен PHYSICAL_ENFORCEMENT_DESIGN.md 0.1.0 для K-04/K-08 XOR, typed target registries и module-local outbox/inbox atomicity. PHYSICAL_DATA_MODEL.md обновлён до 0.3.0, PHYSICAL_INTEGRITY_MATRIX.md до 0.3.0. Сверка показала 59 FK-marked columns, представленных в матрице; stale names исправлены. Создан PHYSICAL_ER_COVERAGE.md 0.1.0: 22/90 таблиц явно присутствуют в трёх обзорных ER views, 68 не визуализированы; PM-AUD-012 не закрыт. PHYSICAL_MODEL_AUDIT.md 0.3.0 остаётся Draft. Этап 3 In Progress, DDL/миграции не создавались.


## 2026-12-17 — Повторный аудит физической модели завершён без приёмки

Повторный статический аудит завершён с verdict NOT PASSED. Создан PHYSICAL_MODEL_REVIEW_REPORT.md 0.1.0; PHYSICAL_MODEL_AUDIT.md 0.4.0. Высокие PM-AUD-001/002/003/005 остаются частично открытыми. Пакет приёмки не выпускается, approval не запрашивается. SQL/DDL/migrations не создавались; этап 3 In Progress.


## 2026-12-17 — Четвёртый цикл физической модели

Пользователь подтвердил порядок следующего цикла: (1) построчная сверка provenance/lifecycle/aliases/merge/versioning; (2) конечные allowlists полиморфных ссылок; (3) события и Outbox/Inbox producer/consumer; (4) ER-представление; (5) заключительный аудит PM-AUD-001–012. Пользователь отдельно подтвердил: этап 3 остаётся In Progress; ADR-009 и ADR-005 Open; privacy/legal gate не снят; к SQL/DDL нельзя переходить до Passed audit и отдельной явной приёмки физической модели.

В ходе сессии созданы три Draft-артефакта: PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.1.0 (первичный охват 12 модулей, но не все агрегаты построчно), PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.1.0 (candidate allowlists, TR-OPEN-001..008), PHYSICAL_EVENT_CONTRACTS.md 0.1.0 (candidate event producers/consumers, EVT-OPEN-001..008). PHYSICAL_MODEL_AUDIT.md обновлён до 0.5.0 и сохраняет NOT PASSED. Ни один gate не закрыт; SQL/DDL/migrations не создавались.


## 2026-12-17 — Дополнительная проверка FK matrix

В процессе подготовки ER relationship inventory выполнена повторная дедупликация PHYSICAL_INTEGRITY_MATRIX.md. Найдены семь повторных строк (argument_component.argument_id, evidence_claim_association.evidence_id, relation.relation_type_id, learning_step.path_id, ai_tool_invocation.job_id, ai_suggestion.job_id, ai_review_outcome.suggestion_id); дубли удалены, документ обновлён до 0.4.0. Осталось 69 уникальных relationship/reference rows, включая 60 local-FK candidate rows и 9 typed/no-direct-FK rows. Это не совпадает напрямую с прежним счётчиком 59 FK-marked columns; требуется column-level reconciliation. PHYSICAL_MODEL_AUDIT.md обновлён до 0.6.0, PM-AUD-006 остаётся partially addressed, audit NOT PASSED.


## 2026-12-17 — Решение владельца по ER-представлению

Пользователь согласовал систему из трёх компактных тематических ER views и исчерпывающего реестра таблиц/связей. Создан PHYSICAL_ER_REGISTRY.md 0.1.0: 90/90 candidate tables, 60 local-FK candidate relationship rows, 40 field-specific typed-reference contracts, 9 typed/no-direct-FK matrix crosswalk rows. PHYSICAL_ER_COVERAGE.md 0.2.0 и PHYSICAL_ER_VIEWS.md 0.2.0 фиксируют, что 22/90 node coverage в overview diagrams является намеренным, а полный статический inventory представлен в реестре. Статически проверены уникальность 90 table IDs, 60 FK row IDs и 40 typed-reference IDs. PM-AUD-012 остаётся Partially Addressed до Mermaid rendering и дальнейшей проверки; PM-AUD-006 остаётся Partially Addressed до column-level reconciliation. PHYSICAL_MODEL_AUDIT.md 0.7.0 и PHYSICAL_MODEL_REVIEW_REPORT.md 0.2.0 сохраняют NOT PASSED. SQL/DDL/migrations не создавались.


## 2026-12-17 — Решение о строгой FK column-level сверке и результат

По предложенному пользователем рабочему шагу выполнена построчная сверка inventory и integrity matrix. Найдено несоответствие component_ref/component_id в Evidence assessment. Поле унифицировано как component_id nullable composite FK. Результат: 60 FK constraints (57 simple + 3 composite), 63 column memberships, 60 distinct FK child columns; матрица после раскрытия composite members содержит те же 60 столбцов, missing=0, extra=0, duplicate declarations=0. Создан PHYSICAL_FK_COLUMN_RECONCILIATION.md 0.1.1. PM-AUD-006 addressed at static/documentary level; DB/DDL validation remains open. Общий аудит NOT PASSED, этап 3 In Progress, SQL/DDL/migrations не создавались.


## 2026-12-17 — Завершение row-level coverage для PM-AUD-005

По следующему пункту плана создана версия 0.2.0 PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md. Она охватывает все 90 записей PHYSICAL_ER_REGISTRY.md: 87 доменных таблиц и 3 ops-owned таблицы. Каждая строка получила отдельную оценку provenance, lifecycle, versioning и alias/merge applicability. Два outbox/inbox patterns остаются условными module-local structures.

Важно: PM-AUD-005 не закрыт. Заполнение 90/90 строк не устраняет обнаруженные пробелы в authoritative physical model: не завершены общая owner-local operation/history envelope, transition ledgers, version snapshot contracts, alias resolver history и merge consumer reconciliation. Audit remains NOT PASSED; Stage 3 In Progress; ADR-009/ADR-005 Open; LDM-OPEN-011 Deferred. SQL/DDL/migrations не создавались.


Дополнительная статическая проверка подтвердила 87/87 точных совпадений domain table IDs и field-list text между physical inventory и ER registry, плюс 3 ops-owned tables. Lifecycle reconciliation 0.2.1 покрывает 90/90 уникальных registry IDs без missing/extra/duplicates. PM-AUD-005 остаётся частично адресованным; общая физическая модель NOT PASSED.


## 2026-12-17 — Переход от диагностики к корректирующему проектированию

Пользователь предложил следующий рабочий шаг для PM-AUD-005: (1) общая envelope operation/actor/provenance/correlation; (2) owner-local история переходов; (3) lifecycle и merge Knowledge Core; (4) последствия merge для межмодульных ссылок; (5) версионирование научных записей, контента, редакционных снимков и AI-контекста; (6) сверка с event contracts и повторная проверка PM-AUD-005.

Выполнен первый интегрированный design cycle. Создан `PHYSICAL_CORRECTIVE_DESIGN.md` 0.1.0 Draft и обновлены связанные физические спецификации и audit reports. Предложение не считается owner-approved; CD-OPEN-001..010 вынесены на рассмотрение. PM-AUD-005 остаётся Partially Addressed; physical audit NOT PASSED; SQL/DDL/migrations не создавались.

## 2026-12-17 — Владелец одобрил CD-OPEN-001..010

Пользователь ответил «да» на предложение принять предложенные принципы корректирующего проектирования. Ответ зафиксирован как явное одобрение всех десяти CD-OPEN решений, но не как приёмка физической модели целиком и не как разрешение на DDL.

В PHYSICAL_CORRECTIVE_DESIGN.md 0.2.0 зафиксированы: merge completion по обязательным consumer acknowledgements; same-node-type merge по умолчанию; отсутствие direct unmerge; запрет автоматического retargeting межмодульных refs; owner-specific state machines; module-local transition ledgers; common operation/actor/time baseline с условной provenance; fail-closed merge eligibility; immutable editorial/AI snapshot manifests; Knowledge Core orchestration receipts без записи в consumer data.

Выполнена материализация 14 структур в physical inventory/dictionary и синхронизация ER registry/lifecycle addendum. Ожидаемый inventory — 104 таблицы. PM-AUD-005 остаётся Partially Addressed, полный аудит NOT PASSED. Следующий шаг — строгая 104-row/field-list reconciliation и завершение TR/EVT contracts.


## 2026-12-17 — Результат статической сверки 104 таблиц

После одобрения CD-OPEN-001..010 и добавления 14 корректирующих структур выполнена точная сверка PDM, ER registry и lifecycle matrix. Во всех трёх документах по 104 уникальных schema.table IDs; PDM↔registry и PDM↔lifecycle совпадают 104/104, missing/extra/duplicate=0. Field lists PDM↔registry совпадают 104/104, mismatch=0. Это закрывает документарный inventory crosswalk, но не PM-AUD-005 целиком: per-aggregate state machines, provenance applicability, resolver/consumer contracts, TR/EVT and runtime enforcement остаются. Общий audit NOT PASSED; DDL запрещён.


## 2026-12-18 — Проектирование lifecycle-состояний агрегатов

Пользователь определил следующий рабочий шаг: разработать подробную матрицу lifecycle-состояний, разрешённых переходов, условий и полномочий для всех 12 модулей. Создан `PHYSICAL_LIFECYCLE_STATE_MACHINES.md` 0.1.0 Draft. Матрица охватывает aggregate kinds, состояния, transition allowlists, логические capability keys, guards, operation/version/idempotency, terminality/reversibility, provenance, cross-module consumer invariants и будущие contract tests.

Обновлены PDM 0.8.0, physical dictionary 0.4.0, lifecycle reconciliation 0.6.0, event contracts 0.4.0 и physical audit 1.3.0. PM-AUD-005 остаётся Partially Addressed; документарная матрица не является owner-approved policy или runtime evidence. Этап 3 In Progress; общий физический аудит NOT PASSED; SQL/DDL/migrations не создавались.

## 2026-12-18 — Строгая сверка lifecycle и матрица contract tests

По следующему рабочему шагу выполнена документарная сверка lifecycle matrix 0.1.0 с physical dictionary, module contracts, workflows and PDM §21.1. Структурно подтверждены 50/50 aggregate kinds и 12/12 owner-local ledgers; найдено 25 semantic/field/workflow findings LSM-XW-001..025. Создан `PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md` 0.1.0 с 50 aggregate suites и 16 cross-cutting future contract-test suites. Обновлены lifecycle matrix 0.2.0, PDM 0.9.0, lifecycle reconciliation 0.7.0, event contracts 0.5.0 и audit 1.4.0. PM-AUD-005 remains Partially Addressed; audit NOT PASSED; tests not executed; no DDL/migrations.


## 2026-12-18 — Решение IAM-01 и начало IAM-02

- Пользователь выбрал вариант B: версионируемые каталоги конфигурации ролей и разрешений, а не immutable unversioned vocabularies и не самостоятельные lifecycle aggregates.
- Решение закреплено ADR-017. Синхронизированы PDM, physical dictionary и lifecycle crosswalk; изменения проверены read-back из GitLab.
- Для IAM-02 подготовлен Draft, который различает прямые access_grant, версионируемые access_policy и policy_assignment. Пять owner decisions ожидают ответа: version pinning, finite scopes, validity semantics, explicit IAM commands vs implicit business approval, policy combination/priority.


## 2026-12-18 — IAM-02: пять решений владельца приняты

- Пользователь явно принял все пять предложений IAM-02. Утверждены exact version pinning, scopes global/module/resource, validity boundaries, explicit IAM commands without implicit domain-workflow side effects, deny-overrides-allow.
- Создан ADR-018 и обновлён ADR index. Синхронизированы physical model/dictionary, lifecycle state machines/crosswalk, typed-reference registry, event contracts, module contracts, workflows, audit/review reports and project state/handoff/backlog.
- Открытым оставлен отдельный вопрос IAM-02-OPEN-06: что происходит с уже активными policy assignments при Superseded/Retired версии политики. Service principal identity and exact event/cache implementation boundary also remain open.
- Пользователь попросил в последующих согласованиях предоставлять нажимные кнопки для выбора/подтверждения, а не требовать копирования текста.


## 2026-12-18 — IAM-02-OPEN-06 и начало IAM-03

- Пользователь принял IAM-02-OPEN-06, вариант A: Superseded блокирует новые назначения, сохраняя уже действующие назначения точной версии; Retired немедленно отключает политику, включая действующие назначения, с fail-closed до явной замены/отзыва.
- Решение внесено в ADR-018, IAM_ACCESS_CONTROL_MODEL.md 0.3.0, PDM 0.12.0, dictionary 0.7.0, lifecycle state machines 0.4.0 и crosswalk 0.4.0. LSM-XW-002 закрыт на уровне design reconciliation.
- Начат IAM-03. Создан IAM_CREDENTIAL_ROTATION_MODEL.md 0.1.0 Draft с пятью предложениями владельцу: atomicity, proof-of-control/failure, compromise scope, session revocation, multiple credentials per kind. LSM-XW-003 остаётся открытым.
- Пользователь ранее попросил предоставлять нажимные кнопки для выбора/подтверждения решений; следующий owner review должен использовать кнопки.


## 2026-12-18 — IAM-03: все пять решений владельца приняты

Пользователь ответил «принимаю всё» на пять предложений IAM-03. Это зафиксировано как явная приёмка всех пяти решений, не как приёмка физической модели или разрешение на DDL. Утверждены: атомарная локальная IAM-транзакция двух отдельных old/new credential transitions после внешнего provision; проверка нового credential через proof-of-control и закрытие при окончательном отказе/expiry; воздействие только на exact compromised credential; отзыв всех активных пользовательских сессий с синхронным IAM enforcement; поддержка нескольких Active credentials одного kind и адресная ротация. Изменения внесены в IAM_CREDENTIAL_ROTATION_MODEL 0.2.0 и связанные физические спецификации. LSM-XW-003 addressed at design level; PM-AUD-005 remains Partially Addressed; overall audit NOT PASSED. DDL/migrations/runtime implementation/tests не создавались.


## 2026-12-18 — LSM-XW-004: Knowledge Entity lifecycle variant C

Пользователь выбрал вариант C. Принят lifecycle enum knowledge_entity: Active, Protected, Retired, Merged; Retiring отражается только в retire_operation. Зафиксированы guards защиты/снятия защиты, операция-обусловленная блокировка на время retire, атомарное завершение Active→Retired с retired_at, атомарный merge source Active→Merged вместе с entity_resolution, ограничения canonical target и resolver contract. Решение синхронизировано в пяти физических спецификациях и проектных регистрах. LSM-XW-004 закрыт на уровне design reconciliation; LSM-XW-006 остаётся отдельным открытым вопросом. Это не приёмка физической модели и не разрешение на DDL; runtime/tests не выполнялись.



## 2026-12-18 — LSM-XW-005 принято владельцем

Пользователь принял предложенную модель entity_alias, external_identifier и duplicate_candidate целиком. Согласованы конечные состояния, переходы, правила уникальности, проверка внешних идентификаторов, сохранение evidence/version snapshots, терминальность и запрет неявного merge. Решение материализовано в PDM 0.15.0, physical dictionary 0.10.0, lifecycle state machines 0.7.0, crosswalk 0.7.0 и corrective design 0.4.0. Добавлены будущие критерии CT-KNOW-02..04; тесты не запускались. Потенциальные дополнительные поля оставлены на field-level reconciliation, новые таблицы не утверждались. Следующая задача — LSM-XW-006.



## 2026-12-18 — LSM-XW-006: operation receipts and recovery

Пользователь принял оба варианта A: retire использует общий принцип owner-local durable receipts без отдельной таблицы; Failed — терминальное состояние, recovery выполняется через NeedsReconciliation до Failed, а после Failed допускается только отдельная compensating operation. В спецификациях зафиксированы конечные operation states/edges, durable receipts по каждой mandatory consumer/reference family, пять dispositions, обязательное отслеживание ReviewRequired, требования к NotApplicableApproved, completion gates merge/retire, стабильные operation/ack idempotency keys, безопасный retry, cancellation boundary, terminal Failed и compensation. Согласовано, что Knowledge Core не пишет в consumer-owned данные; для retire нет отдельной receipt/status table, используется owner-local reconciliation/inbox/aggregate-history contract. Физическое размещение receipt metadata не выдумывается и остаётся на field-level reconciliation.

Синхронизированы PDM 0.16.0, dictionary 0.11.0, lifecycle state machines 0.8.0, crosswalk 0.9.1, event contracts 0.9.0 и corrective design 0.5.0; расширены CT-KNOW-05..07 как будущие тесты. LSM-XW-006 Addressed at design level. Это не означает тестового/runtime/DB подтверждения или приёмки физической модели. Physical audit NOT PASSED; SQL/DDL/migrations запрещены. Следующий finding — LSM-XW-007.



## 2026-12-18 — LSM-XW-007: contextual media asset availability

Пользователь выбрал вариант A: availability_state вычисляется для конкретного контекста использования, а не как единый глобальный флаг. Зафиксированы независимые измерения: scan_status (Pending/Scanning/Passed/Failed/Error/Stale, привязка к checksum и scanner/policy version), rights_status (Unknown/PendingReview/Granted/Restricted/Denied/Revoked/Expired, версионированное решение с доказательствами и scope), lifecycle_state (Active/Retired), derived availability_state (Available/Restricted/Pending/Unavailable per typed use_context). Определены fail-closed precedence, hard-deny приоритет над pending, условия Restricted, немедленное действие rights revocation, invalidation при смене bytes/policy/security threat, storage loss, reference-specific usage role/context checks, serving-time re-evaluation и cache/projection invalidation.

Quarantine трактуется как handling condition, не lifecycle; Rejected/Revoked не являются lifecycle states media_asset. Синхронизированы PDM 0.17.0, dictionary 0.12.0, lifecycle 0.9.0, crosswalk 0.10.0, corrective design 0.6.0, event contracts 1.0.0. CT-CONT-03/04 расширены как будущие contract tests, не запускались. Новые таблицы, поля и physical context registry не утверждены; точное mapping scan/rights evidence/version/context остаётся на field-level reconciliation. LSM-XW-007 Addressed at design level only; physical audit NOT PASSED; SQL/DDL/migrations запрещены. Следующий finding — LSM-XW-008.

## 2026-12-18 — P-01 принят владельцем: LSM-XW-008..010

Пользователь принял все 11 решений пакета P-01, вариант A. Frozen принадлежит только content_revision, immutable/no thaw; correction создаёт новую ревизию; одна активная рабочая линия на content+locale; точный freeze snapshot pinning; Retired content item блокирует новые операции, но существующую публикацию снимает только Editorial Workflow. Scientific lifecycle отделён от epistemic/evidence/consensus/editorial; Argument Complete означает структурную полноту; Evidence–Claim association независима; Source Verified подтверждает identity/provenance, не доверие. Graph сохраняет фиксированную восьмёрку; Graph owns taxonomy; relation type versions immutable; deprecation/retirement не переписывает существующие relations.

Обновлены PDM 0.18.0, dictionary 0.13.0, lifecycle 0.10.0, crosswalk 0.11.0, corrective design 0.7.0, event contracts 1.1.0, audit 1.8.0, review report 1.2.0, PROJECT_STATE 1.1.16, HANDOFF 1.2.8, BACKLOG 1.0.23. Будущие CT-CONT-05..08, CT-SCI-01..05, CT-GRAPH-01..04 определены, не запускались. Read-back подтверждён. LSM-XW-008..010 Addressed at design level; PM-AUD-005 Partially Addressed; physical audit NOT PASSED. Новые таблицы/поля не утверждены; field mapping открыт; DDL/SQL/migrations запрещены. Следующий пакет — P-02.

Пользователь принял все 11 решений, вариант A. Frozen принадлежит только content_revision, immutable/no thaw; correction создаёт новую ревизию; одна активная линия на content+locale; точный freeze snapshot; Editorial владеет unpublish/retract. Scientific lifecycle отделён от epistemic/evidence/consensus/editorial; Argument Complete означает структурную полноту; Evidence–Claim association независима; Source Verified подтверждает identity/provenance, не доверие. Graph сохраняет фиксированную восьмёрку; Graph owns taxonomy; relation type versions immutable; deprecation/retirement не переписывает существующие relations.

Обновлены PDM 0.18.0, dictionary 0.13.0, lifecycle 0.10.0, crosswalk 0.11.0, corrective 0.7.0, events 1.1.0, audit 1.8.0, review 1.2.0, PROJECT_STATE 1.1.16, HANDOFF 1.2.8, BACKLOG 1.0.23. CT-CONT-05..08, CT-SCI-01..05, CT-GRAPH-01..04 определены, не запускались. Read-back подтверждён. LSM-XW-008..010 Addressed at design level; PM-AUD-005 Partially Addressed; physical audit NOT PASSED. Новые таблицы/поля не утверждены; field mapping открыт; DDL/SQL/migrations запрещены. Следующий пакет — P-02.



## 2026-12-18 — P-02 owner acceptance: LSM-XW-011..013

Пользователь принял все 11 решений P-02, вариант A. Согласованы канонические machine codes submission; возврат из triage/review через ChangesRequested; resubmission с сохранением submission identity, но новым review cycle и exact Frozen snapshot; immutable appeal outcomes Uphold/ReopenReview/Remand; отдельная publication_schedule identity на каждую попытку и новая identity для retry; явная republish с новым publication_event/snapshot; emergency unpublish с durable audit и обязательным post-incident review.

Обновлены PDM 0.18.1 §26, dictionary 0.13.1 §4.12, lifecycle 0.10.1 §16, crosswalk 0.11.1 §16, corrective design 0.7.1 §12, events 1.1.1 §16, WORKFLOWS 1.0.2 §1.6, MODULE_CONTRACTS 1.0.3, audit 1.8.1, review 1.2.1, PROJECT_STATE 1.1.17, HANDOFF 1.2.9, BACKLOG 1.0.24. CT-EDIT-05..09 определены как будущие критерии, не запускались. LSM-XW-011..013 Addressed at design level only. Field-level mapping остаётся открытым; новых таблиц/колонок нет; PM-AUD-005 Partially Addressed; physical audit NOT PASSED; DDL/SQL/migrations запрещены.



## 2026-12-18 — P-03 partial decision: P03-01

Пользователь принял вариант A для P03-01: повторный запуск возобновляет существующую import_job с сохранением import_job_id и operation_id, начиная с последней подтверждённой контрольной точки. Уже выполненные операции владельцев не повторяются; повторяются только неподтверждённые идемпотентные команды с устойчивыми idempotency keys. Частичное применение остаётся NeedsReconciliation до сверки результатов.

P03-02..05 пока не согласованы. LSM-XW-014 не закрывается; полный контракт и синхронизация спецификаций выполняются после согласования оставшихся решений. DDL/SQL/migrations и исполняемые тесты не создавались/не запускались.

## 2026-12-18 — P-03 complete owner decision set

Пользователь принял P03-01 и P03-02 по отдельности, затем единым пакетным выбором P03-03, P03-04 и P03-05 — все варианты A. Полный набор решений P-03: retry/resume с сохранением import_job_id и operation_id и последней подтверждённой контрольной точкой; запрет повторного исполнения подтверждённых owner operations; cancel/reject только до Applying; после начала применения — reconciliation без глобального rollback; durable receipts хранятся каждым owner module локально; staging recovery — только по owner evidence и безопасный retry с прежним idempotency key; Reported только после окончательной сверки всех records/commands и полного immutable report.

Это owner acceptance решений, а не приёмка физической модели. LSM-XW-014 может считаться addressed at design level только после синхронизации и read-back; physical audit NOT PASSED; SQL/DDL/migrations и исполняемые тесты не разрешены/не выполнялись.

## 2026-12-18 — P-04: пять решений владельца приняты

Пользователь принял единым пакетом все пять рекомендуемых решений A: Search — безопасное возобновление только неподтверждённой индексации и rollback новой версией конфигурации; Learning — path-version управляет доступностью шагов без автоматического изменения их lifecycle, прогресс сохраняется; AI — полный allowlist переходов ai_job и отдельные результаты provider/tool invocations с безопасным same-key retry/reconciliation; Public — новая попытка rebuild, fail-closed для устаревших проекций, терминальность Redirected/Rejected и проверяемая реактивация Disabled; Administration — durable receipt от доменного владельца, reconciliation неизвестного результата, same-key retry, append-only audit_event.

Это приёмка design decisions, не приёмка физической модели. Никакие новые таблицы/колонки/event schemas не утверждены. Тесты не запускались, физический аудит остаётся NOT PASSED, PM-AUD-005 Partially Addressed, этап 3 In Progress. Следующий пакет P-05 (LSM-XW-020..025).

## 2026-12-18 — P-05: шесть сквозных решений владельца приняты

Пользователь принял единым пакетом все шесть рекомендуемых решений A: (020) детерминированная обязательность полей по transition code; (021) серверная авторизация на границе модуля-владельца, deny-by-default/deny-overrides-allow, SoD/COI и ограниченный emergency access; (022) field-specific typed-reference allowlists и owner resolvers с fail-closed; (023) события только по явно утверждённым transition/producer/consumer edges; (024) единый принцип owner-controlled aggregate versions, immutable fact revisions и projection watermarks; (025) privacy minimization без самовольного назначения сроков retention/erasure/legal hold.

Синхронизированы спецификации и журналы. CT-XC-01..06 определены как будущие критерии, тесты не запускались. ADR-010, TR-OPEN-001..008, EVT-OPEN-001..008 и LDM-OPEN-011 не закрыты. PM-AUD-005 Partially Addressed, физический аудит NOT PASSED, этап 3 In Progress. Новые таблицы/поля/event schemas и SQL/DDL/migrations не утверждены.

## 2026-12-18 — P-06: начало финальной статической сверки

Пользователь подтвердил переход к P-06: 104 candidate tables, 50 aggregate kinds, field-level typed references/provenance, event producer/consumer edges, future contract-test criteria и повторный аудит PM-AUD-001..012.

Первые проверки подтвердили 104/104 table IDs (90 base + 14 corrective), 101/101 catalog mappings, 12/12 owner-local ledgers и 50/50 aggregate kinds. Обнаружены семь устаревших key/reference summaries в ER Registry; они синхронизированы с PDM. В ER Registry обнаружен ошибочный подсчёт 40 typed-reference contracts: фактически 31 field-specific entries, а восемь TR-OPEN items — отдельные owner decisions. Исправлено. Найдено 296 lifecycle transition edges и пять неоднозначных code labels. Событийный каталог содержит 31 candidate event и 141 candidate consumer assignment; EVT-OPEN-001..008 остаются открытыми. В crosswalk найдено 79 уникальных future CT IDs; тесты не запускались.

Синхронизированы PDM 0.18.5, dictionary 0.13.5, ER registry 0.4.1, provenance 0.7.2, lifecycle 0.10.5, crosswalk 0.11.6, typed references 0.4.2, events 1.1.5, enforcement 0.1.1, audit 1.8.5, review 1.2.5 и проектные регистры. Уточнено, что producer-local outbox создаётся только при явно утверждённом event edge.

P-06 пока не завершён: пять transition-code ambiguities, TR-OPEN-001..008, EVT-OPEN-001..008, per-transition field applicability и независимые ADR/legal/DB gates остаются. Физический аудит NOT PASSED, этап 3 In Progress. Никаких SQL/DDL/migrations, runtime tests или физической приёмки нет.

## 2026-12-18 — P-06: 13 решений приняты, синхронизация и повторный аудит

Пользователь принял все 13 решений A. Пять неоднозначных групп transition codes нормализованы; retire_operation.reject/cancel разделены. В LSM добавлена полная матрица 306/306 per-transition field profiles по восьми полям envelope/event. TR-OPEN-001..008 зафиксированы как owner-approved finite policies; 31 field-specific reference rows без изменений. Обновлены физические спецификации и project registers.

Повторный аудит после синхронизации: NOT PASSED; все независимые gates сохранены. PM-AUD-001/002/003/005/008/009/012 Partially Addressed; PM-AUD-010 Deferred; PM-AUD-011 Open; PM-AUD-004/006/007 documentary Addressed. Нет DDL/SQL/migrations, executable tests или физической приёмки.

## 2026-12-18 — P-06 cross-document cleanup

Устранены устаревшие формулировки по TR-OPEN-001..008 в Typed Reference Registry, ER Registry, Enforcement Design, Lifecycle, Crosswalk, IAM model, PDM и Audit. Все 12 изменённых проектных/спецификационных файлов прочитаны обратно из GitLab. Статические проверки: 306/306 профилей; 31 reference row; owner-approved allowlists согласованы. Resolver implementation/tests остаются открытыми; PM-AUD-002 Partially Addressed. Общий аудит NOT PASSED, Stage 3 In Progress.

## 2026-12-18 — ADR-005 evidence package

Создан ADR-005 decision package 0.1.0: сравнение Markdown, JSON block tree и hybrid envelope; round-trip fixture/evidence plan и acceptance criteria. ADR-005/PM-AUD-011 остаются открытыми; формат не выбран, тесты не выполнялись. Требуется уточнить область действия ARTICLE_CONTENT_POLICY.md.


## 2026-12-18 — Решение владельца по области действия ARTICLE_CONTENT_POLICY.md

Пользователь утвердил Option D для ADR-005 и ARTICLE_CONTENT_POLICY.md: отдельный Markdown source file требуется для каждой статьи канонического редакционного корпуса HLA независимо от происхождения. Правило не распространяется автоматически на необработанные внешние файлы, произвольные сообщения/комментарии/обсуждения, технические записи, метаданные и структурированные данные. Нативный не-Markdown оригинал сохраняется. Уточнение области действия принято; канонический формат A/B/C не выбран, ADR-005 и PM-AUD-011 остаются открытыми до сравнительных evidence tests.


## 2026-12-18 — ADR-005 test corpus preparation

Создан manifest `docs/data-model/ADR-005_CONTENT_FORMAT_TEST_FIXTURES.md` 0.1.0 с шестью классами фикстур и десятью сравнительными assertions. Найден существующий Markdown article sample в prototype/v0.6.1; его происхождение и разрешение на использование требуют подтверждения. Остальные тестовые случаи должны быть синтетическими. Уточнено, что корневая ARTICLE_CONTENT_POLICY.md — нормативная, а копия в prototype — исторический снимок. Тесты не запускались.


## 2026-12-18 — ADR-005 synthetic fixture set created

Созданы F-02..F-06, read-back пройден; F-05 JSON syntax validated. F-04 проверяет отдельное хранение Markdown editorial source и native HTML original. F-01 остаётся условной из-за необходимости подтвердить provenance/разрешение. Сравнительные сериализаторы и round-trip tests ещё не запускались.


## 2026-12-18 — Утверждение P-07 и первый evidence run

Пользователь утвердил P-07 как единый пакет закрытия всех независимых evidence gates, с сохранением запрета на закрытие этапа 3 без успешного аудита и отдельной приёмки физической модели. Подготовлен P07_EVIDENCE_GATE_REGISTER.md; в нём gates разделены по владельцам, критериям и зависимостям.

Первый ограниченный ADR-005 prototype run: B/C прошли round-trip одной синтетической semantic-модели; текущий A prototype теряет link syntax и вложенную структуру. Это не выбор формата и не закрытие ADR-005. Фикстуры F-02..F-06 отдельно проверены на синтаксис/границы, F-01 не использована без подтверждения provenance/permission. Результат зафиксирован в ADR-005_COMPARISON_RUN_001.md.

В первичной readiness-проверке не обнаружены docker, psql и Mermaid CLI; следовательно, DB constraints и Mermaid rendering не запускались. Выявлен version/source-reference drift в физических спецификациях. ADR-009/010/011, EVT-OPEN-001..008 и LDM-OPEN-011 остаются открытыми/отложенными; Stage 3 In Progress; physical audit NOT PASSED; no SQL/DDL/migrations.

## 2026-12-18 — P-07.1 сверка реестра ADR и IAM решений

Проверено, что ADR-009/010/011 присутствуют как нормативные разделы docs/architecture/ADR/README.md. Реестр обновлён до 1.2.1; исправлен устаревший статус ADR-018 по IAM-02-OPEN-06, который владелец уже принял. IAM_ACCESS_CONTROL_MODEL синхронизирован до 0.3.3 с принятыми IAM-03-OPEN-01..05 из IAM_CREDENTIAL_ROTATION_MODEL 0.2.0. Сверены актуальные source-reference headers физических артефактов и проверяемый список audit; read-back выполнен. Новые архитектурные решения не принимались.

## 2026-12-18 — P-07 сводка подготовки и сверки

Синхронизированы текущие source-reference headers физических спецификаций, audit checked-artifact list и review report. Подготовлены evidence inventories по БД/поиску, IAM capability families и privacy data locations. Все результаты документарные/подготовительные; DB/renderer/runtime/workload/security tests и legal review ещё не выполнены. ADR-009/010/011 и LDM-OPEN-011 не закрыты, physical audit 1.9.3 NOT PASSED, Stage 3 In Progress.

## 2026-12-18 — P-07.3 corpus and SQLite evidence

Выполнен полный ограниченный прогон A/B/C по синтетическим F-02..F-06: 15/15 round-trips Pass, 51 assertions, 0 failures. Option A исправлен через сохранение точного Markdown source body; F-03 содержит nested paragraph edge case. Созданы reproducible harness, pinned requirements, README, machine result и comparison report. F-01 исключена до подтверждения provenance/permission. ADR-005 не закрыт и формат не выбран.

Дополнительно SQLite 3.46.1 in-memory synthetic probe: 8/8 выбранных engine-behavior checks Pass. Это не полная проверка HLA-модели и не выбор движка. ADR-009/P07-G07 остаются Open. Physical audit 1.9.4 NOT PASSED; Stage 3 In Progress; no SQL/DDL/migrations; physical-model acceptance не готовилась.


## 2026-12-18 — P-07.3 IAM, event and workload/ACL

Проведён ограниченный pure-function probe принятых IAM-02 инвариантов: 23/23 Pass; полный permission matrix и runtime authorization boundary остаются открытыми. Создана сверка EVT-OPEN-001..008; candidate events/edges не утверждались, все 306 event applicability остаются NotApplicable. Подготовлен workload/ACL benchmark protocol на основе query map; benchmark не запускался, численные цели не назначались. LDM-OPEN-011 остаётся Deferred. Audit 1.9.6 NOT PASSED, Stage 3 In Progress.


## 2026-12-18 — P-07.3 итоговая синхронизация сессии

P-07.3 продолжен по независимым направлениям. ADR-005: 15/15 synthetic round-trips, 51 assertions, 0 failures; Option A сохраняет исходный Markdown, F-03 включает nested paragraph. SQLite probe 8/8; IAM accepted-invariant probe 23/23. Созданы event gate reconciliation и workload/ACL protocol; event schemas/edges не утверждались, workload benchmark не выполнялся. Privacy inventory — только подготовка; LDM-OPEN-011 Deferred.

Итоговые версии: gate register 0.4.5; physical audit 1.9.9 NOT PASSED; review report 1.2.14 NOT PASSED; PROJECT_STATE 1.1.35; HANDOFF 1.3.16; ROADMAP 1.0.27; BACKLOG 1.0.41. Ни один gate не закрыт; Stage 3 In Progress; no SQL/DDL/migrations; physical acceptance not prepared.


## 2026-12-18 — P-07 final read-back

Read-back подтверждён для harness и run-results (15/15), SQLite probe (8/8), IAM probe (23/23), event reconciliation, workload/ACL protocol, privacy inventory, audit/review и проектных регистров. Финальные версии: gate register 0.4.6; audit 1.9.9 NOT PASSED; review report 1.2.14 NOT PASSED; PROJECT_STATE 1.1.36; HANDOFF 1.3.17; ROADMAP 1.0.28; BACKLOG 1.0.42. Ни один gate не закрыт. Stage 3 In Progress. No SQL/DDL/migrations; physical acceptance not prepared.


## 2026-12-18 — ADR-005 normative record synchronized

ADR-005 обновлён до 0.4.0 и включает run 002 (15/15 synthetic round-trips, 51 assertions, 0 failures) с ограничениями. Аудит обновлён до 1.10.0 NOT PASSED; review report 1.2.15 NOT PASSED; P-07 register 0.4.7; PROJECT_STATE 1.1.37; HANDOFF 1.3.18; ROADMAP 1.0.29; BACKLOG 1.0.43. Формат A/B/C не выбран, ADR-005 остаётся Open. No gates closed; Stage 3 In Progress.


## P-07.3 SQLite extended probe — 2026-12-18

Дополнительный SQLite probe: 6/6 synthetic checks Pass на SQLite 3.46.1; подтверждены cycle guard, NO ACTION/RESTRICT timing, single-writer contention, FTS5 exact Cyrillic token и savepoint rollback. PostgreSQL runtime недоступен; full model validation и engine choice не выполнены. ADR-009/011 остаются Open; physical audit NOT PASSED.


## P-07.4 resolver test-plan design — 2026-12-18

Создан план тестирования resolver для всех 31 typed-reference fields с 20 positive/negative vectors. Это подготовка, не исполнение; точная permissions matrix и owner adapters остаются open. Новых архитектурных решений не принималось.


## P-07.3 ADR-005 parser/sanitizer probe — 2026-12-18

Дополнительный компонентный прогон ADR-005: 29/29 Pass — Markdown parser edge cases, hostile HTML/URL sanitizer matrix, PyYAML SafeLoader rejection. Это не полное serializer/fuzz/security/migration доказательство. Формат A/B/C не выбран, ADR-005 Open.


## P-07.5 unified package — 2026-12-18

По запросу пользователя шесть оставшихся направлений и последующие зависимые действия объединены в единый пакет P-07.5. Один рабочий цикл и integrated re-audit; шесть независимых evidence gates и owner approvals сохраняются. Подготовка пакета не является выполнением тестов или закрытием gates.


## P-07.5 execution checkpoint 001 — 2026-12-18

- WS-1 component probe: 420/420 assertions Pass (200 deterministic generated Markdown parser cases + 20 hostile sanitizer cases); seed 20261218; Python 3.13.5 / Mistune 3.2.1 / Bleach 4.1.0. Not serializer-linked, renderer-integrated or XSS certification; A/B/C remain unselected and F-01 excluded.
- WS-6 capability check: PostgreSQL binaries/server/client, Docker/Podman, Mermaid CLI, Hypothesis and PostgreSQL drivers unavailable. PostgreSQL full-model validation, cross-engine comparison and Mermaid render blocked.
- WS-2/WS-3/WS-4/WS-5 remain active; resolver test doubles, additional IAM boundary tests, event decision reconciliation and synthetic corpus/ACL correctness oracles remain to execute.
- No owner decision or policy inferred; no gate closed. Physical audit 1.10.5 and review report 1.2.19 NOT PASSED; Stage 3 In Progress; no physical acceptance or SQL/DDL/migrations.


## P-07.5 WS-3 supplementary IAM boundary probe — 2026-12-18

The additional pure-function boundary probe returned 8/12 Pass and 4 Fail. The isolated evaluator/test double fails open when policy state is unknown, no applicable policy exists, the policy is expired, or global policy scope is malformed. This is a test-double conformance defect, not evidence of a production bypass. Correct against already accepted IAM-02 fail-closed rules and rerun. ADR-010 / PM-AUD-002 remain open; no permission matrix or provider decision inferred.


## P-07.5 WS-3 corrected IAM boundary run 002 — 2026-12-18

The isolated IAM-02 evaluator/test double was corrected to fail closed on unknown policy state, missing applicable policy, expired policy context and malformed global policy scope. The baseline 23 checks and supplementary 12 boundary checks now pass: **35/35 combined**. The initial 8/12 failure is retained as historical evidence. This is pure-function test-harness evidence only, not production authorization. ADR-010 remains Open; PM-AUD-002 remains Partially Addressed pending full permission matrix, owner resolvers and runtime enforcement evidence.


## P-07.5 WS-5 workload/ACL correctness smoke — 2026-12-18

Parameterized synthetic generator and ACL oracle executed: 40 entities, 50 relations, 100 search documents, 8 users, seed 20261218; corpus SHA-256 `fdf059bc610fdbbd4bab483f9fd9f0b222be2099da5d77e4b492c90e6e8cee5b`; 19/19 correctness assertions Pass. Public results enforce the five approved source kinds and current + Published + Public; protected access delegates to explicit owner-boundary allow. This is correctness smoke only, not workload baseline, performance benchmark, EXPLAIN or SLO. ADR-011 Open; PM-AUD-008 Partially Addressed.


## P-07.5 WS-2 typed-reference resolver test-double run — 2026-12-18

Generic owner-adapter test doubles executed for 8/31 fields with explicit finite owner-approved policies: 100/100 assertions Pass. Remaining 23 fields remain blocked from this executable subset; no policy was inferred. Exact registered module-code values were not available in the reviewed contract, so no positive module scope was invented. This is test-double evidence only; production resolvers and full authorization remain unverified. PM-AUD-002 Partially Addressed; ADR-010 Open.


## P-07.5 WS-4 event owner decision batch — 2026-12-18

Prepared `P07_EVENT_OWNER_DECISION_BATCH.md` 0.1.2 with 31 candidate event families and 141 candidate producer-consumer assignments reconciled from PHYSICAL_EVENT_CONTRACTS.md. It groups EVT-OPEN-001..008 into one decision-ready review. No schemas/edges/subscriptions approved; all eight gates remain Open; event applicability remains NotApplicable. Recommended review is per event/edge, not blanket approval of all 141 candidates.


## P-07.5 consolidated owner decision batch — 2026-12-18

Prepared P07_OWNER_DECISION_BATCH.md 0.1.1 with OD-01..OD-08: ADR-005 format, ADR-009 engine, ADR-010 matrix, remaining resolver policies, event gates, workload baseline, LDM-OPEN-011 privacy/legal and separate physical-model acceptance. Recommended package disposition: continue evidence work under already approved contracts and keep unresolved gates open. Package-level disposition can be accepted together or amended row-by-row. No new architecture choice is approved by the batch.

### P-07.5 continuation — 2026-12-19


## P-07.5 execution checkpoint 002 — 2026-12-19

- Added `adr005-harness/serializer_linked_probe.py`: deterministic A/B/C serializer → deserializer → Mistune renderer → Bleach sanitizer matrix over F-02..F-06 plus ten hostile Markdown payloads, safe-link retention and unknown-version rejection. This is test design committed to GitLab; it has **not executed**.
- Added `p07-resolver/resolver_policy_boundary_probe.py`: additional fail-closed and cross-field-isolation vectors over the same eight explicitly approved finite policies. No new resolver field or target kind was added; resolver coverage remains 8/31 and 23 fields remain blocked. This probe has **not executed**.
- Added the `p07-evidence` Python 3.13 CI job to run existing serializer, component, parser, resolver, IAM and workload/ACL probes and retain machine artifacts.
- Commit: `62f4858a6ec7a36d21e26678ad5f0bfc7ff08eee`. GitLab push pipeline `3219823364` failed before job creation; pipeline reports no jobs. An explicit pipeline creation attempt was rejected because GitLab requires identity verification to run CI jobs. Therefore no new assertion count, test pass, or execution result is claimed.
- Static GitLab read-back confirmed the committed CI definition and both new scripts. Runtime execution and generated machine results remain blocked pending GitLab identity verification.
- IAM and workload/ACL remain at their previously verified evidence: IAM 35/35 pure-function assertions; workload/ACL 19/19 synthetic correctness assertions. These were not re-executed in this checkpoint.
- ADR-005, resolver, IAM, workload/ACL and all other independent gates remain Open. Physical audit remains NOT PASSED; Stage 3 In Progress. No owner decision, production schema, SQL/DDL or migration was created.


## Checkpoint 002 amendment — machine-result persistence

- Follow-up commit `ed7aef79a0f412445860b5b5553d1e306d575178` updates the resolver, IAM and workload/ACL probes to write machine-readable JSON on execution: `typed-resolver-run-002.json`, `iam-boundary-run-002.json`, and `workload-acl-run-002.json`. The CI artifact list now retains these outputs alongside serializer-linked and resolver-policy-boundary results.
- This is an artifact-persistence improvement only. No probe has executed; the GitLab push pipeline `3219826874` again failed before job creation (zero jobs). Identity verification remains the execution blocker.
- Latest repository HEAD: `ed7aef79a0f412445860b5b5553d1e306d575178`. All independent gates remain Open; no results are promoted.


## 2026-12-19 — Naming decision

User confirmed that the project must be called **HLA**. Legacy `прежнее название`/`прежнее название` references were normalized in searchable text across both active GitLab branches. Historical Git history and the binary preview archive were retained unchanged.


## 2026-12-19 — Перенос HLA в GitHub и восстановление evidence CI

Пользователь подтвердил https://github.com/shubinlabs как окончательное место размещения HLA. В репозитории доступны docs/project/CHAT_LOG.md и WORK_LOG.md; это структурированные записи проектных обсуждений и работ, не дословный экспорт всех диалогов ChatGPT. Проверены две ветки и перенесённая Git-история; GitHub Pages deployment прошёл успешно. P-07.5 evidence workflow перенесён в GitHub Actions и после исправления двух дефектов harness завершился успешно (run 8). Machine artifact hla-p07-evidence-8 скачан и проверен; подробные результаты и ограничения внесены в HANDOFF.md, PROJECT_STATE.md, ROADMAP.md и WORK_LOG.md. Никакие evidence gates не закрыты; Stage 3 остаётся In Progress, physical audit NOT PASSED. Main branch protection ещё не настроена.


## 2026-12-19 — P-07.5 evidence reconciliation and delta review

После успешного GitHub Actions run 13 пользовательский проектный процесс продолжен по P-07.5. Добавлен P07_5_EXECUTION_CHECKPOINT_003.md; P07_EVIDENCE_GATE_REGISTER обновлён до 0.6.2, P07_UNIFIED_EXECUTION_PACKAGE — до 0.1.7. Дополнительные результаты отражены для P07-G01/G03/G04/G09 без закрытия gates. Проведён focused evidence delta review: PHYSICAL_MODEL_AUDIT 1.11.3 и PHYSICAL_MODEL_REVIEW_REPORT 1.2.27; PM-AUD-002/008/011 остаются Partially Addressed, общий verdict NOT PASSED. HANDOFF/PROJECT_STATE/ROADMAP/WORK_LOG синхронизированы. Следующий этап — read-back и продолжение оставшихся независимых evidence workstreams, затем integrated audit. Никаких SQL/DDL/migrations или physical acceptance.


## 2026-12-19 — Завершение синхронизации и read-back

Завершены пункты синхронизации после GitHub Actions run 13: обновлены P-07 evidence register 0.6.2, execution package 0.1.7, physical audit 1.11.3 и review report 1.2.27; HANDOFF, PROJECT_STATE, ROADMAP, WORK_LOG и CHAT_LOG прочитаны обратно из GitHub. Исправлено уточнение количества gates: P07-G01..G11, все остаются Open/Deferred по своим условиям. Следующие действия — оставшиеся независимые evidence workstreams и integrated audit; физический аудит NOT PASSED, Stage 3 In Progress, no SQL/DDL/migrations or physical acceptance.


## 2026-12-19 — Правка первого экрана главной страницы

Пользователь попросил изменить порядок наложения рисунка первой книги и тонкой декоративной полосы внизу полноэкранного блока: книга должна перекрывать полосу. В `prototype/v0.6.1/styles.css` поднят слой `.hero-art` выше `.hero-bottomline` (`z-index: 3` против `2`). Правка записана в канонический GitHub-репозиторий; браузерная визуальная проверка не выполнялась.


## 2026-12-19 — Усиление визуальной правки и сброс кеша

После сообщения пользователя о том, что изменение не отображается, исправление усилено: hero-контейнер получил `isolation: isolate`, иллюстрация — `z-index: 4`, нижняя линия — `z-index: 2`. В `index.html` добавлен параметр версии к URL CSS, чтобы браузер запросил свежий файл. Первоначальный GitHub Pages deployment был успешным, но фактическое отображение у пользователя не подтвердилось; новый deployment ожидает проверки.


## 2026-12-19 — Переименование GitHub-аккаунта и правила ветвления

Пользователь уточнил, что изменилось только имя существующего GitHub-аккаунта: pavel-shubin → shubinlabs. API-профиль подтвердил неизменный account ID 52544144 и тип User; переноса на другой аккаунт или в организацию не было. Канонический репозиторий — https://github.com/shubinlabs/human-life-architecture, публичный сайт — https://shubinlabs.github.io/human-life-architecture/. Актуальные ссылки используют shubinlabs; исторические упоминания старого логина сохраняются в датированных записях происхождения и миграции.

Согласована схема ветвления: отдельная stage-<number>/<work-package> от main для каждого этапа/пакета; отдельная chat-fixes/<topic> от активной ветки этапа для независимых исправлений из параллельных чатов с PR обратно в ветку этапа; отдельная chat-fixes/<topic> от main для независимых общепроектных исправлений; maintenance/<topic> для сопровождения. Завершённая ветка этапа попадает в main только через Pull Request после проверок, аудита и приёмки. Созданы ветки maintenance/github-account-rename-v2 и stage-03/mermaid-er-audit. Защита main в GitHub пока выключена и требует отдельной настройки; до этого правило PR-only действует процедурно.


## P-07.5 WS-6 Mermaid rendering and ER coverage — 2026-12-19

- Active Stage 3 branch: stage-03/mermaid-er-audit-v4.
- GitHub Actions workflow: HLA Mermaid validation, run 16; run URL: https://github.com/shubinlabs/human-life-architecture/actions/runs/50391986371; conclusion: success.
- Pinned renderer: Mermaid CLI 11.4.2; GitHub-hosted Ubuntu/Node.js 22/Python 3.13; Puppeteer configured with no-sandbox flags for the hosted runner.
- Rendered 9/9 fenced Mermaid blocks successfully: six architecture diagrams and three physical ER views. SVG artifact: hla-mermaid-rendered-16 (artifact ID 17268252467; 49,220 bytes), uploaded and available in the workflow run.
- ER coverage check passed: 3 ER views, 56 relationship lines, 63 unique diagram entities, 104 registry tables, 63/63 exact entity-to-registry matches, 41 tables intentionally omitted from compact overview nodes.
- Static edge crosswalk: 60 local-FK constraint rows / 58 unique parent-child table pairs; six conceptual typed-reference associations are explicitly distinguished from FKs; nine unique FK pairs are intentionally not drawn in the compact views and are listed in PHYSICAL_ER_VIEWS.md / PHYSICAL_ER_COVERAGE.md.
- P07-G08 Passed at documentation/render scope; PM-AUD-012 Passed at bounded documentary/render scope. This does not validate database constraints or production relationships.
- PostgreSQL/DDL/runtime referential-integrity validation remains unrun; ADR-009 remains Open. Overall physical audit remains NOT PASSED; other independent evidence gates remain open/deferred. No SQL/DDL/migrations or physical-model acceptance.


## 2026-12-19 — HLA branch handoff after Mermaid/ER closure

- PR #4 (GitHub account rename and branch governance) merged into main: https://github.com/shubinlabs/human-life-architecture/pull/4.
- PR #7 (Mermaid rendering and ER coverage) merged into main: https://github.com/shubinlabs/human-life-architecture/pull/7.
- Canonical GitHub identity remains the same account ID 52544144, now named shubinlabs. Canonical repository and Pages URLs use shubinlabs.
- Active Stage 3 continuation branch: stage-03/p07-next-evidence-gates, created from the post-merge main.
- P07-G08 and PM-AUD-012 are Passed at bounded documentary/render scope. Run 36 revalidated the latest PR branch: 9/9 Mermaid blocks rendered; ER node mapping 63/63; 104 registry tables; artifact hla-mermaid-rendered-36 uploaded.
- Next executable workstream: P07-G01 expanded property/fuzz testing plus migration/backward-compatibility and editorial diff/merge evidence using only synthetic fixtures F-02..F-06. F-01 remains excluded until provenance/permission is confirmed. Do not select a canonical content format; ADR-005 remains Open.
- After executable P07-G01 work, continue other unblocked evidence workstreams, preserve unresolved owner decisions as blockers, then run the integrated PM-AUD-001..012 re-audit.
- Other gates remain open/deferred; physical audit remains NOT PASSED; Stage 3 remains In Progress. No SQL/DDL/migrations or physical-model acceptance.


## 2026-12-19 — Prototype v0.6.1: author portrait gallery

- Replaced the ten author-gallery SVG references with direct image-file URLs for Public Domain / CC0 portraits from Wikimedia Commons: Aristotle, Plato, Confucius, Augustine, Thomas Aquinas, René Descartes, John Locke, David Hume, Charles Darwin and Epictetus.
- Recorded each source page, direct asset URL, rights status and descriptive note in `prototype/v0.6.1/content/authors/author-images-main.json` (manifest 1.1.0). Ancient authors are represented by later historical/artistic depictions, not verified likenesses.
- Updated gallery copy and image loading policy; retained the responsive portrait layout: large image area separate from card text, separate profile image column, stacked layout on narrow screens, and distinct popover portrait area. CSS cache key bumped to `20261219-5`.
- Main commit: `98c50eb615fb57775d3520153e3c1972f1a30deb`.
- GitHub Pages deployment: [run 50406216027](https://github.com/shubinlabs/human-life-architecture/actions/runs/50406216027) — SUCCESS. HLA evidence checks: [run 50406216074](https://github.com/shubinlabs/human-life-architecture/actions/runs/50406216074) — SUCCESS.
- Scope note: image files are currently served from Wikimedia's direct static image host rather than mirrored into the Git repository; this avoids the previous Commons page/redirect URLs but leaves image delivery dependent on Wikimedia availability. Visual rendering on the live page still needs owner confirmation.
- This prototype update does not change Stage 3 status, physical-model audit status, or any Stage 3 evidence gate.


## 2026-12-19 — Merge PR #23 и конфликт с обновлённым main

Пользователь разрешил merge PR #23 и поручил проверить Pages deployment и публикацию. Первая попытка merge отклонена GitHub из-за merge conflicts: `main` успел получить более свежие изменения галереи портретов. Принято решение сохранить их и перенести CTA «Читать статью» на актуальный main renderer, а журналы дополнить на базе свежих версий main. После синхронизации — повторные проверки, merge и контроль публикации.


## 2026-12-19 — PR #23 влит и опубликован

Пользователь разрешил merge PR #23. После синхронизации с актуальным main PR успешно влит (merge commit `57621322530b1bea239667e21d99eb4772d80392`). Последующий commit main `d560793b7edd1dc0123fea4822ba710f76e924f1` сохранил CTA «Читать статью» (`data-article="01-02"`). GitHub Pages deployment run `50407633526` завершился SUCCESS; Deploy step сообщил `Reported success!`; environment URL: https://shubinlabs.github.io/human-life-architecture/. Artifact `github-pages` содержит приложение и статью 01-02. Прямой браузерный визуальный fetch не удался в этой сессии; визуальную приёмку на стороне владельца можно выполнить отдельно.


## 2026-12-19 — Главная страница: статьи и обложка книги

По обратной связи владельца подготовлено изменение главной страницы: две карточки доступных статей вместо одиночной кнопки, которая всегда открывала `01-02`; кликабельная обложка ведёт к оглавлению книги 01. Обложка выровнена, добавлены адаптивная компоновка и состояния клавиатурного фокуса. Изменения находятся в ветке `fix/home-article-discovery-and-cover-link`; merge, автоматические проверки и публикация GitHub Pages ещё ожидаются. Визуальную приёмку после публикации должен подтвердить владелец. Статусы этапа 3 не изменены.


## 2026-12-19 — PR #27 merged and GitHub Pages published

- Пользователь одобрил пакетное изменение главной страницы; PR [#27](https://github.com/shubinlabs/human-life-architecture/pull/27) успешно влит в `main` merge commit `0a8748725416ed819b402e1bde4787c9febff082`.
- GitHub Actions на merge SHA: Mermaid validation run [50408971138](https://github.com/shubinlabs/human-life-architecture/actions/runs/50408971138) (при последней проверке ещё выполнялся); evidence checks run [50408971145](https://github.com/shubinlabs/human-life-architecture/actions/runs/50408971145) — SUCCESS; Pages deploy run [50408971182](https://github.com/shubinlabs/human-life-architecture/actions/runs/50408971182) — SUCCESS, все шаги deploy завершены успешно.
- Pages artifact `github-pages` ID `17275069137`, 116,968 bytes. Архив artifact был скачан и проверен: содержит `index.html`, `styles.css`, `src/ui/renderers.js`, `src/app.js`, article data и markdown для `01-01` и `01-02`; renderer содержит карточки статей и `data-book="01"`, CSS — стили карточек и интерактивной обложки.
- GitHub Pages deployment job сообщил `Reported success!` и environment URL https://shubinlabs.github.io/human-life-architecture/ . Прямой внешний браузерный fetch через доступный web-инструмент вернул Internal Error; следовательно, успешная публикация и содержимое опубликованного артефакта подтверждены, но живое визуальное отображение на стороне браузера пользователя не подтверждено. Требуется пользовательская визуальная приёмка (обновить страницу без кеша и проверить обе статьи и обложку).
- В `main` выполнен read-back renderer и CSS: изменения PR присутствуют. Этап 3, физическая модель и evidence gates по смыслу UI-задачи не меняются.


## 2026-12-19 — Справочник авторов: исправление состава и портреты

Пользователь поручил восстановить полный каталог авторов, сохранить прежние ссылки из статей и обновить изображения только открытыми источниками. Проверка исходника показала, что массив `authors` содержит 43 уникальные записи: первый подсчёт 15 был ошибочным из-за смешанного формата ключей. В статье 01.2 обнаружено 39 уникальных ссылочных ID; итоговая проверка подтверждает, что все они разрешаются в карточки и повторяющихся ID нет. Временные дубли были удалены. Манифест портретов обновлён до 1.2.0: 16 источников Public Domain/CC0, связанные с 16 author_id; права и возможные территориальные ограничения зафиксированы на уровне источников. Итоговый commit очистки: `2fb3cc674edca64450d69d1fac1e0f368b90db8d`. Осталось подтвердить deployment последнего SHA и визуально проверить карточки и загрузку портретов на сайте. Этап 3 не затрагивался.


## 2026-12-19 — Публикация справочника авторов

Итоговый SHA `2fb3cc674edca64450d69d1fac1e0f368b90db8d` опубликован GitHub Pages: run `50409562166` SUCCESS, artifact `17276367121`, environment URL https://shubinlabs.github.io/human-life-architecture/. Проверка кода в GitHub read-back: 43 уникальные карточки, все 39 ссылок статьи 01.2 разрешаются, 16 источников изображений записаны в манифесте 1.2.0. Evidence checks run `50409562357` SUCCESS. Mermaid validation run `50409562552` был отменён на установке CLI и не проверял JavaScript-прототип. Web-инструмент не смог загрузить опубликованную страницу, поэтому пользовательская визуальная проверка галереи и портретов остаётся открытой. Статус Stage 3 не менялся.


## 2026-12-19 — Итоговая публикация справочника авторов

Полный каталог содержит 43 уникальные карточки; все 39 ссылочных ID из статьи 01.2 разрешаются, дубликатов нет. Галерея использует полный массив. В манифесте 1.2.0 — 19 портретов с открытым статусом Public Domain/CC0 и проверяемыми страницами источников. Портрет Конфуция исключён из-за CC BY-SA 4.0 в метаданных; неподтверждённые изображения не используются. Runtime-проверка content.js прошла: 43 карточки, 39 ссылок, 19 портретов, 0 несоответствий с манифестом. Кодовый SHA `cdde19cd3abba9336f5855cf98f70d1ac4b135a2` опубликован GitHub Pages: run `50410232072` SUCCESS, artifact `17276671672`, 119,204 bytes, URL https://shubinlabs.github.io/human-life-architecture/. Evidence checks `50410232006` SUCCESS. Визуальный fetch сайта через web-инструмент вернул Internal Error, поэтому браузерная визуальная приёмка остаётся открытой. Stage 3 не затронут.

## 2026-12-19 — Главная: компактная высота первого экрана (PR #31)

- Подготовлена корректировка hero-блока главной: desktop/tablet используют viewport-aware высоту и компактные внутренние отступы; мобильная версия сохраняет естественную высоту, но уменьшает карточки статей и кликабельную обложку. Обе карточки статей, переход с обложки к оглавлению книги 01, адаптивность и keyboard focus states сохранены.
- CSS cache key повышен до `20261219-7`. Для низких desktop/tablet viewport минимальная высота hero ограничена доступной высотой экрана, чтобы min-height не отменял viewport constraint.
- Кодовые commits исходной ветки: CSS `ac3a0a3b7c7cde5487db1e3fe9c2abd97953d3a2`, HTML/cache key `2a535f60dcc0a4937fe07dfd9dde3ae97101f3ec`; актуальная ветка `chat-fixes/homepage-hero-viewport-fit-v2`, PR [#31](https://github.com/shubinlabs/human-life-architecture/pull/31). После синхронизации HLA Mermaid validation run [50410977180](https://github.com/shubinlabs/human-life-architecture/actions/runs/50410977180) завершился SUCCESS: проверка ER-view coverage и рендер всех Mermaid-блоков прошли; artifact `hla-mermaid-rendered-347` (49,220 bytes, SHA-256 `eaf85dc7a6aa3c4b9dfad22acfe5247e081e864d04bd0c3f66f4fa5e15049fe3`). Это Mermaid CI, не browser/website test. Pages deployment и браузерная визуальная приёмка остаются после merge.
- Это UI-корректировка и не меняет Stage 3: In Progress; physical model Draft; physical audit NOT PASSED; independent evidence gates остаются без изменений.


## 2026-12-19 — PR #31 merged: homepage viewport fit published

- Пользователь разрешил merge PR [#31](https://github.com/shubinlabs/human-life-architecture/pull/31). GitHub подтвердил успешное объединение; merge commit [870f178a7247578ce3828653cc3fd2332f449837](https://github.com/shubinlabs/human-life-architecture/commit/870f178a7247578ce3828653cc3fd2332f449837). Read-back `main` подтвердил, что HEAD совпадает с merge commit.
- На merge SHA `870f178a7247578ce3828653cc3fd2332f449837` успешно завершились все три workflow: HLA Mermaid validation [run #357](https://github.com/shubinlabs/human-life-architecture/actions/runs/50411512171) — SUCCESS; HLA evidence checks [run #126](https://github.com/shubinlabs/human-life-architecture/actions/runs/50411512065) — SUCCESS; Deploy HLA to GitHub Pages [run #127](https://github.com/shubinlabs/human-life-architecture/actions/runs/50411512058) — SUCCESS. Pages job: все 8 шагов, включая Prepare website, Upload artifact и Deploy, завершились успешно.
- GitHub Pages artifact `github-pages` ID `17277348236`, размер 119,516 bytes, SHA-256 `a494a0f9277eb2744cd40c7c472c9714117fe2f4436698d5e3dd5ea4475c76b3`. Опубликованный сайт: https://shubinlabs.github.io/human-life-architecture/ . Доступные проверки подтверждают успешный deploy и созданный Pages artifact; содержимое архива отдельно не распаковывалось, а live browser rendering не подтверждался. Требуется визуальная приёмка владельца после hard refresh.
- Read-back `main` подтвердил CSS `styles.css` с viewport-aware hero и ограниченным min-height для коротких экранов, а также `index.html` с cache key `20261219-7`. Все четыре PCS-файла обновляются этим итогом; UI-задача не меняет статус Stage 3, physical model, physical audit или independent evidence gates.


## 2026-12-19 — PR #32 merged: homepage hero original height restored

- По явному разрешению владельца объединён PR [#32](https://github.com/shubinlabs/human-life-architecture/pull/32), merge commit [6289a87c402f9dc946157f37c0091f88f40e8d2a](https://github.com/shubinlabs/human-life-architecture/commit/6289a87c402f9dc946157f37c0091f88f40e8d2a). PR закрыт с merged=true; read-back ветки main подтвердил совпадение HEAD с merge commit.
- В `prototype/v0.6.1/styles.css` восстановлена исходная минимальная высота hero 560px, `height:auto` позволяет блоку расширяться по содержимому и не обрезать карточки статей; сохранены responsive overrides. `prototype/v0.6.1/index.html` использует CSS cache key `20261219-8`. Read-back main подтвердил CSS blob `7e991eb72ad2b083c27e4593b328f6bff7bd5be9` и HTML blob `659f63461b1431bfa56865efd166f0a41ae0f33a`.
- На merge SHA `6289a87c402f9dc946157f37c0091f88f40e8d2a` HLA Mermaid validation [run #387](https://github.com/shubinlabs/human-life-architecture/actions/runs/50413707693) — SUCCESS; HLA evidence checks [run #131](https://github.com/shubinlabs/human-life-architecture/actions/runs/50413707702) — SUCCESS; Deploy HLA to GitHub Pages [run #132](https://github.com/shubinlabs/human-life-architecture/actions/runs/50413707883) — SUCCESS. Pages artifact `github-pages` ID `17277844402`, 119,450 bytes. Опубликованный сайт: https://shubinlabs.github.io/human-life-architecture/ . Успешный Pages job и артефакт подтверждены; live browser rendering не подтверждён, требуется визуальная приёмка владельца после hard refresh.
- Эта UI-корректировка не меняет Stage 3 (In Progress), physical model (Draft), physical audit (NOT PASSED) или independent evidence gates.


## 2026-12-19 — Article and chapter navigation

- В прототипе HLA добавлена навигация чтения: внизу доступных статей размещены переходы к предыдущей/следующей доступной статье и возврат к содержанию главы; внизу страниц глав — переходы к соседним главам, возврат к оглавлению книги и список глав текущей части.
- Маршрутизация использует существующие `data-article`, `data-chapter` и `data-book` обработчики. Название текущей главы в хлебных крошках и заголовке теперь соответствует выбранному пункту. Для материалов в разработке переходы обозначены как недоступные; пустые страницы статей не открываются.
- Доступными для чтения остаются только статьи 01-01 и 01-02; навигация между ними не предполагает готовность статей 01-03/01-04. Соседние главы доступны как структура, их содержимое остаётся помеченным «В разработке».
- Обновлён CSS cache key до `20261219-17`. Изменения ограничены навигацией прототипа; Stage 3 остаётся In Progress, physical model Draft, physical audit NOT PASSED, independent evidence gates без изменений.
- Feature branch: `ui/article-chapter-navigation-01`. После PR/merge выполнить read-back, проверки GitHub Actions и подтвердить Pages deployment; визуальная проверка в браузере отдельно не заявляется.


## 2026-12-19 — Article top navigation and breadcrumbs

- В начало обеих доступных статей добавлена компактная навигация: интерактивные хлебные крошки «Книга 01 → Глава 01 → Статья», отдельный возврат к содержанию главы и компактные переходы к предыдущей/следующей доступной статье. Внизу статьи сохранена прежняя навигация и кнопка возврата к главе.
- Хлебные крошки используют существующие обработчики `data-book`, `data-chapter` и `data-article`; недоступные соседние статьи показаны неактивными. Добавлены адаптивные стили в рамках существующих цветовых переменных и компонентов.
- CSS cache key обновлён до `20261219-18`. Изменение ограничено чтением статей; Stage 3 остаётся In Progress, physical model Draft, physical audit NOT PASSED, independent evidence gates без изменений.


## 2026-12-19 — PR #46 merged: article top navigation and breadcrumbs

- PR [#46](https://github.com/shubinlabs/human-life-architecture/pull/46) объединён в `main` squash commit `e39f5411fa71cbb850363f42166d3e5fb0d878a0`. Read-back `main` подтвердил новые хлебные крошки и компактную верхнюю навигацию в `renderers.js`, стили в `styles.css`, cache key `20261219-18` в `index.html`.
- Обновлены и записаны PCS документы. На момент записи все три Actions workflow для merge SHA находились в очереди: Mermaid validation run `50425910563`, GitHub Pages deploy run `50425910639`, evidence checks run `50425910642`. Публикация ещё не подтверждена; дождаться завершения deploy и проверить deployment job.
- Изменение UI не меняет Stage 3 (In Progress), physical model (Draft), physical audit (NOT PASSED) или independent evidence gates.


## 2026-12-19 — Author catalogue view modes and open portrait additions

- Каталог авторов получил переключатель между крупным режимом (по умолчанию, прежний текущий вид) и компактными миниатюрами. Выбор сохраняется в localStorage под ключом hla-author-view; при недоступности хранилища переключение работает в текущей сессии.
- Компактный режим: более плотная адаптивная сетка, уменьшенные изображения, скрыты расширенные описания и подписи; крупный режим сохраняет прежнюю компоновку. Кнопки имеют aria-pressed и работают через общую делегированную обработку кликов.
- Коллекция увеличена с 19 до 22 портретов. Добавлены Симона де Бовуар (CC0 1.0, 1955), Ибн Рушд (авторская передача в Public Domain worldwide, 323×326) и Поль Рикёр (CC0 1.0, 1999, 1786×2500). Manifest version 1.3.0; все 22 asset mappings согласованы с runtime-данными.
- Михаил Бахтин не добавлен из-за территориально ограниченного PD Russia статуса без подтверждения для США. Ошибочно найденное фото таблички Fonds Ricœur не использовано как портрет.
- Проверки на commit 6976dd8684eac33a1b3c1bb8e577f333ff5f6268: 43 автора / 43 уникальных ID; 22 портрета; 22 записи манифеста; 0 mismatch; app.js и content.js syntax PASS; оба режима рендерят по 43 карточки; CSS brace balance 0. GitHub Actions: Mermaid validation run 50428013706 pending, evidence checks 50428013645 queued, Pages deploy 50428013719 queued (на момент фиксации PCS).
- Изменение ограничено библиотекой авторов; Stage 3, physical model, audit status и evidence gates не менялись.


- Follow-up integrity correction: the PCS documentation commit initially used a stale base tree and reverted the comma separating new portrait map entries. The syntax issue was corrected in commit 4d46d05e338f3c6416e96476251e66b9c144a960. Final read-back confirms content.js parses; 43 unique author IDs, 22 portrait records, 0 manifest/runtime mismatches, both display modes render 43 cards, app.js syntax passes, CSS brace balance is 0. Fresh Actions runs for the final code commit: evidence 50428121640, Pages deploy 50428121670, Mermaid validation 50428121620 (queued/pending at the time of this note).


## 2026-12-19 — Focus Mode immersive reading zoom (PR #49)

- По прямому решению пользователя изменения внесены сразу через GitHub, без локального этапа. PR [#49](https://github.com/shubinlabs/human-life-architecture/pull/49) squash-merged в `main`; merge commit `7ba0c43f29386a9bd645cd8f41648437c372fcf7`.
- В `prototype/v0.6.1/styles.css` режим `reading-focus-mode` раскрывает `.article-main` поверх интерфейса на 90% viewport (inset 5vh/5vw), затемняет и размывает фон, блокирует прокрутку страницы и увеличивает типографику. Текущая настройка базового размера шрифта сохраняется.
- В `prototype/v0.6.1/src/ui/reader-settings.js` добавлен выход по Escape и клику вне `.article-main`; Escape сначала закрывает открытую панель настроек, а при следующем нажатии выходит из Focus Mode. Выход сохраняет настройки и возвращает фокус кнопке режима. В `index.html` обновлён CSS cache key до `20261219-22`.
- Read-back из `main` подтвердил все три файла и их содержимое. На merge SHA запущены GitHub Actions: Mermaid validation run `50429047870`, evidence checks run `50429047890`, GitHub Pages deploy run `50429047946`; на момент записи все выполнялись. Публикация не считается подтверждённой до успешного завершения Pages deployment.
- Браузерная визуальная проверка пользователем ещё не выполнена. Изменение ограничено режимом чтения; Stage 3 остаётся In Progress, physical model Draft, physical audit NOT PASSED, independent evidence gates без изменений.


- Follow-up: PR [#50](https://github.com/shubinlabs/human-life-architecture/pull/50) squash-merged в `main`, commit `2bcec017d8d1948bbdc7b30584d548f1ebae4c6c`. Уточнён приоритет Escape: сначала закрывается открытая панель настроек чтения, затем следующее нажатие закрывает Focus Mode. Read-back кода и PCS выполнен; deployment после этого follow-up merge отдельно проверяется.

## 2026-12-19 — Уплотнение миниатюр и пополнение библиотеки портретов

- В компактном режиме каталога авторов увеличена плотность сетки: 6 колонок на широких экранах, 5 до 1120 px, 4 до 900 px, 3 до 760 px, 2 до 480 px и 1 на очень узких экранах. Уменьшены карточные отступы и миниатюры, сохранены крупный режим и адаптивная читаемость имён.
- Добавлены 4 проверенных изображения к ранее не имевшим портретов авторам: Конфуций (публикация 1905 года, PD-US), Мэн-цзы (PD-Art с указанием статуса репродукции в США), Нагарджуна (авторское worldwide PD release; фотография статуи, не прижизненный портрет), Марк Аврелий (CC0; фотография античного бюста). У каждого изображения сохранены источник, URL и точное описание типа изображения.
- Манифест обновлён до 1.4.0: 26 assets, 26 уникальных author_id. В каталоге остаются 17 авторов без изображения: для найденных кандидатов не подтверждён требуемый PD/CC0 статус одновременно для США и страны происхождения либо это неподходящие/неверифицированные изображения. Не ослаблялась прежняя политика лицензирования; CC BY/CC BY-SA и юрисдикционно неполные кандидаты не добавлялись.
- Изменение ограничено каталогом авторов, CSS и манифестом изображений. Stage 3, physical model, audit status и evidence gates не менялись.


## 2026-12-19 — Focus Mode sizing refinement (80% viewport)

- По запросу пользователя Focus Mode изменён: карточка чтения занимает 80% ширины и 80% высоты viewport (отступы 10% по каждой стороне). Типографика статьи увеличивается в 1.25 раза относительно выбранного размера чтения; пропорционально увеличены лид-абзац и заголовки. Выход по Escape и клику вне карточки сохранён.
- Обновлён CSS cache key до `20261219-24`. Изменение ограничено Focus Mode; статусы Stage 3, physical model, physical audit и independent evidence gates не меняются.
- Кодовая правка выполняется напрямую в GitHub; после merge требуется подтвердить GitHub Actions и Pages deployment. Визуальная браузерная приёмка владельца остаётся отдельной.


## 2026-12-19 — Focus Mode stronger zoom and taller panel

- По следующей просьбе пользователя увеличена высота панели Focus Mode: `inset: 2vh 10vw`, то есть около 96% высоты viewport при сохранении ширины 80% и небольших верхнего/нижнего отступов.
- Масштаб типографики статьи увеличен с 1.25× до 1.5× относительно выбранного размера чтения; соответствующим образом масштабированы лид-абзац и заголовки. Существующие выход по Escape и клику вне панели сохранены.
- CSS cache key обновлён до `20261219-25`. Изменение касается только представления Focus Mode; статусы Stage 3, physical model, physical audit и independent evidence gates не меняются. После merge проверяются GitHub Actions и Pages deployment; визуальная приёмка владельца остаётся отдельной.


## 2026-12-19 — Focus Mode typography doubled

- По запросу пользователя размер всего текста в Focus Mode увеличен ещё вдвое: коэффициент основного текста изменён с 1.5× на 3× относительно выбранного размера чтения; лид-абзац и h3 также увеличены вдвое, h2 — с пропорциональным удвоением диапазона clamp (до 128px максимум). Размер панели сохранён: 80% ширины и 96% высоты viewport.
- Сохранены прокрутка внутри панели, затемнение фона, выход по Escape и клику вне панели. CSS cache key обновлён до `20261219-26`.
- Изменение ограничено типографикой Focus Mode; статусы Stage 3, physical model, physical audit и independent evidence gates не меняются. Требуется визуальная приёмка владельца.


## 2026-12-19 — Focus Mode typography reduced to 2x

- По обратной связи пользователя размер текста в Focus Mode уменьшен в 1.5 раза: основной коэффициент изменён с 3× на 2× относительно выбранного размера чтения. Лид-абзац и h3 также приведены к коэффициенту 2×; h2 пропорционально уменьшен (clamp 53–85px с вычисляемой средней величиной).
- Геометрия панели сохранена: 80% ширины и 96% высоты viewport (`inset: 2vh 10vw`). Затемнение, внутренняя прокрутка, выход по Escape и клику вне панели не менялись. CSS cache key обновлён до `20261219-27`.
- Изменение касается только типографики Focus Mode; Stage 3 остаётся In Progress, physical model — Draft, physical audit — NOT PASSED, independent evidence gates без изменений. Публикацию считать подтверждённой только после успешного GitHub Pages deployment; визуальная приёмка владельца остаётся отдельной.


## 2026-12-19 — Focus Mode typography fine-tuned to 1.75x

- По обратной связи пользователя типографика Focus Mode ещё немного уменьшена: коэффициент основного текста, лид-абзаца и h3 изменён с 2× на 1.75× относительно выбранного размера чтения; h2 уменьшен пропорционально (clamp 47–75px).
- Геометрия панели сохранена: 80% ширины и 96% высоты viewport (`inset: 2vh 10vw`). Существующие затемнение, внутренняя прокрутка, выход по Escape и клику вне панели не менялись. CSS cache key обновлён до `20261219-28`.
- Изменение ограничено типографикой Focus Mode; статусы Stage 3, physical model, physical audit и independent evidence gates не меняются. Публикация требует подтверждённого Pages deployment; визуальная приёмка владельца остаётся отдельной.


## 2026-12-19 — Author portrait licensing expansion and attribution

- По явному разрешению владельца каталога расширена политика изображений: Public Domain, CC0, CC BY и CC BY-SA. Для CC-лицензированных файлов зафиксированы автор, источник, точная лицензия и ссылка на её условия.
- Добавлены 4 проверенных изображения: Чарльз Тейлор (CC BY-SA 4.0), Морис Мерло-Понти (CC BY 3.0), Майкл Томаселло (CC BY-SA 3.0 Germany; Wikimedia VRT подтвердил разрешение на свободное использование) и аль-Фараби (фотография памятника, CC BY-SA 4.0). Тип памятника не выдаётся за прижизненный портрет.
- В профиле автора отображается атрибуция: автор изображения, ссылка на источник и точная лицензия. Манифест обновлён до 1.5.0. Итого 30 изображений на 43 автора; 13 авторов пока без проверенного изображения. Неизвестные и ограниченные по юрисдикции варианты не добавлялись.
- Изменения ограничены каталогом авторов и отображением атрибуции; статусы Stage 3 и остальные evidence gates не меняются.


## 2026-12-19 — Visible image credits in author cards

- Атрибуция CC BY/CC BY-SA теперь видна не только в полном профиле, но и непосредственно в карточке автора: имя автора изображения и точная лицензия. Полные ссылки на источник и текст лицензии остаются в профиле автора.
- Обновлён CSS cache key до `20261219-28`. Остальные части HLA не затрагивались.


## 2026-12-19 — Chronological author catalogue

- Каталог авторов разбит на пять историко-хронологических периодов: Античность, Средние века, Раннее Новое время, XIX век и XX–XXI века.
- Внутри каждого периода авторы с изображениями расположены по году рождения; авторы без изображения перемещены в конец соответствующего периода и также упорядочены по году рождения. Для Лао-цзы и Нагарджуны использованы приблизительные традиционные датировки.
- Общее количество авторов и изображения не менялись. Обновлён CSS cache key до `20261219-29`. Stage 3 и остальные evidence gates не затрагивались.


## 2026-12-19 — Confucius portrait and refined no-image placeholders

- Заменено изображение Конфуция на гравированный портрет из издания *Confucius Sinarum Philosophus* (1687). Wikimedia Commons указывает Public Domain Mark 1.0 и подтверждает общественное достояние в США (публикация до 1931 года); источник и статус лицензии внесены в манифест.
- Заглушки авторов без изображения обновлены: вместо инициалов в карточках и профилях отображается лаконичный стилизованный силуэт на мягком тематическом фоне с небольшими цветовыми вариациями. Сами записи авторов и состав библиотеки не менялись.
- Обновлён CSS cache key до `20261219-30`. Stage 3 и остальные evidence gates не затрагивались.


## 2026-12-19 — Реализация прямой загрузки PDF статей

- Реализована согласованная функция прямого скачивания PDF для обеих доступных статей: формат A4, кириллический шрифт Roboto, единое оформление HLA и сохранение структуры содержимого.
- Экспорт берёт актуальный DOM статьи при нажатии, включая несохранённые локальные правки редактора. Добавлены кнопки, генератор PDFMake, обработчик загрузки и оформление.
- При синхронизации сохранены девять коммитов main после общей базы, включая обновления каталога авторов и их записи в PCS. PR #56 остаётся отдельной веткой до завершения проверок и приёмки.


## 2026-12-19 — PDF export merged and published

- PR #56 успешно влит в main (squash commit `49d924d9572d1f7797c60e49404d5181a1c7a039`). Прямая загрузка PDF доступна на обеих статьях; синхронизация сохранила параллельные обновления каталога авторов.
- Mermaid validation PR #56 — SUCCESS (run #50433046151); HLA evidence checks после merge — SUCCESS (run #50433143413); GitHub Pages deployment — SUCCESS (run #50433143231).
- Фактическое создание и скачивание PDF в браузере вручную не проверено; это остаётся отдельной пользовательской проверкой. Stage 3 и архитектурные evidence gates не менялись.


## 2026-12-19 — Expanded author detail window

- Окно подробной информации об авторе расширено до 1120 px на широких экранах и перестроено в две колонки: крупное изображение слева, биография, идеи и труды справа. Изображение отображается целиком через `object-fit: contain`, без обрезки; высота окна адаптируется к экрану.
- На мобильных устройствах содержимое складывается в одну колонку, портрет сохраняет пропорции и полностью помещается в доступную область. Окно центрируется в viewport, а не привязывается к карточке-триггеру.
- Изменены `styles.css`, `src/ui/author-popover.js`, cache-busting версии CSS/модуля в `index.html`. Публикация выполняется напрямую в `main` по явному разрешению пользователя; проверить CI и Pages deployment после commit.


- CSS cascade follow-up: explicit `#popoverPortrait img` overrides guarantee `object-fit: contain` against the legacy ID selector, including the mobile layout; stylesheet cache key advanced to `20261219-32`.


## 2026-12-19 — Homepage book-card cleanup

- На главной странице устранён вызов `Array.map(bookCard)`, который передавал индекс и сам массив в параметры `bookCard`; массив воспринимался как `showStructure=true`, поэтому первые четыре карточки ошибочно показывали «5 частей · 25 глав».
- Для первых четырёх карточек явно отключено отображение структуры. В библиотеке счётчики частей и глав сохранены. Обновлены cache-busting параметры приложения и renderer module.
- Изменение ограничено представлением главной страницы; состав книг, описания, страницы книг и статусы Stage 3/evidence gates не менялись. Проверки и Pages deployment выполняются через PR.


## 2026-12-19 — Homepage book-card cleanup: merged and published

- PR #58 squash-merged в `main`; merge commit `be7000a721a18bb806497b2ae5cd1ece8e221a14`. Исправление скрывает счётчики «5 частей · 25 глав» у первых четырёх карточек на главной; счётчики полной библиотеки сохранены.
- После merge подтверждены успешные GitHub Actions на том же commit: Mermaid validation run #50434514269 — SUCCESS; HLA evidence checks run #50434514193 — SUCCESS; GitHub Pages deployment run #50434514162 — SUCCESS.
- Изменение затрагивает только отображение главной страницы. Состав книг, описания, страницы книг и статусы Stage 3 / physical model / physical audit / evidence gates не менялись.
- PCS readback после merge и публикации выполнен для всех четырёх документов.


## 2026-12-19 — Author library compact thumbnails

- В режиме «Миниатюры» карточки авторов уплотнены и выровнены по сетке: пять колонок на широком экране с адаптацией до одной колонки на узких экранах; портреты уменьшены до 44×52 px.
- При сохранении компактной высоты карточка показывает имя, годы и область деятельности, а также короткий двухстрочный фрагмент описания. Служебная атрибуция изображения и подпись действия скрыты только в миниатюрном режиме; полные сведения остаются доступны в подробной карточке автора.
- Изменён только CSS миниатюр и cache-busting key в index.html (20261219-33); структура каталога, данные авторов и полноразмерное окно автора не менялись. Прямое обновление main выполнено по явному разрешению пользователя. Проверить Actions и Pages deployment для итогового commit.


## 2026-12-19 — Author thumbnails: corrective implementation

- При проверке замечания пользователя обнаружено, что предыдущий commit `9289c6ae5fbec05a4fe721c13c160cc75e56377b` обновил cache key, но не содержал CSS-правил компактного режима: `.author-grid-compact` отсутствовал, поэтому миниатюры визуально оставались крупными.
- Исправление внесено непосредственно в CSS селекторы фактической разметки `.author-grid.author-grid-compact` и `.author-card`: 5/4/3/2/1 колонок по ширине экрана, карточка от 86 px, портрет 44×52 px, ограничение имени/лет/описания по строкам; служебная атрибуция и действие скрыты только в компактном режиме.
- `prototype/v0.6.1/index.html` обновлён на cache key `20261219-34`. Большой режим, окно автора, данные и состав каталога не затронуты.
- Исправление опубликовано в `main`; требуется подтвердить Pages deployment и остальные Actions на итоговом commit. Не считать визуальную приёмку пользователя выполненной до его проверки.
