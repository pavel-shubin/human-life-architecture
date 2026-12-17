# AZH — передача контекста

**Версия:** 1.0.0  
**Актуально на:** 2026-12-17  
**Репозиторий:** pavel-shubin/human-life-architecture · branch main

## Обязательный протокол

В начале сессии читать HANDOFF.md → PROJECT_STATE.md → ROADMAP.md, затем только относящиеся к задаче спецификации. В процессе фиксировать решения, изменения, проверки и дефекты в GitLab. В конце обновлять PROJECT_STATE.md, HANDOFF.md, WORK_LOG.md и CHAT_LOG.md. Не считать запись успешной без read-back.

## Текущая точка

- Этап 1 «Аудит проекта» — **Accepted 2026-12-17** с сохранёнными ограничениями и findings.
- Этап 2 «Архитектурная спецификация» — **In Progress**; архитектурный комплект 1.0.0 подготовлен, выполняется повторный аудит.
- Все решения владельца DEC-01..DEC-12 — **Accepted**.
- ADR-016 — **Accepted**.
- Программирование production-системы не начиналось. Этап 3 не активировать до явной приёмки этапа 2.

## Принятые архитектурные ограничения

1. Модульный монолит, 12 логических модулей.
2. Каждый модуль владеет своими данными и инвариантами; взаимодействие через явные application contracts; прямой cross-module table access и циклические зависимости запрещены.
3. Девять утверждённых типов узлов и восемь групп отношений сохраняются.
4. Один канонический версионируемый источник контента; формат хранения остаётся Open до сравнительной проверки.
5. Целевая модель — публичная научно-образовательная платформа с защищёнными административной и редакционной зонами. На этапе разработки и ранней эксплуатации допустимо локальное размещение; local profile не открывается в Интернет по умолчанию.
6. Разделены технические и научно-редакционные полномочия.
7. WCAG 2.2 AA — целевой стандарт.
8. Внешняя передача данных ИИ выключена по умолчанию; allowlist и human approval обязательны; автономная публикация запрещена.
9. ZIP-import — quarantine → validate → stage → preview → approve → apply → reconcile/report; импорт не публикует.
10. Search/graph/HTML/public read models — производные и перестраиваемые; search engine выбирается после тестов.
11. SLO/RPO/RTO — после workload baseline; backup подтверждается restore drill.

## Архитектурные документы

- docs/architecture/ARCHITECTURE_SPECIFICATION.md
- docs/architecture/MODULE_CONTRACTS.md
- docs/architecture/DOMAIN_MODEL.md
- docs/architecture/WORKFLOWS.md
- docs/architecture/SECURITY_DEPLOYMENT.md
- docs/architecture/REQUIREMENTS.md
- docs/architecture/TRACEABILITY.md
- docs/architecture/QUALITY_AND_ACCEPTANCE.md
- docs/architecture/ADR/README.md
- docs/architecture/ARCHITECTURE_AUDIT.md
- docs/architecture/OWNER_DECISIONS.md

## Открытые технические решения

ADR-009 — конкретный стек; ADR-005 — формат канонического контента; ADR-010 — identity provider/session/MFA и полная permissions matrix; ADR-011 — поисковый движок; ADR-013 — численные SLO/RPO/RTO и backup provider/location; hosting/network implementation. Эти вопросы не блокируют архитектурный baseline, если спецификация явно фиксирует критерии выбора и этап закрытия.

## Точка продолжения

Завершить повторный аудит комплекта 1.0.0; проверить трассировку, статусы, ссылки и проектные журналы; зафиксировать остаточные findings с ответственными этапами; подготовить docs/architecture/STAGE_02_ACCEPTANCE.md. Представить пакет владельцу. До явной приёмки не начинать программирование/этап 3.

## Ограничения достоверности

- Полные оригинальные тексты пяти утверждённых архитектурных пакетов не обнаружены в текущем дереве; использовать только подтверждённое содержание и не называть реконструкцию оригиналом.
- Ручные проверки прототипа и их ограничения описаны в docs/audit/DEFECT_REGISTER.md.
- Наличие архитектурного контроля в документе не означает, что он уже реализован или runtime-tested.


## Обновление 2026-12-17 — повторный аудит и пакет приёмки этапа 2

Архитектурный комплект 1.0.0 доработан: MODULE_CONTRACTS, DOMAIN_MODEL, WORKFLOWS, SECURITY_DEPLOYMENT, REQUIREMENTS (25 FR/20 NFR), TRACEABILITY (25/25 и 20/20), QUALITY_AND_ACCEPTANCE, ADR-001..016. Повторный документарный аудит выполнен; disposition ARCH-FND-001..011 зафиксирован в ARCHITECTURE_AUDIT.md. Подготовлен docs/architecture/STAGE_02_ACCEPTANCE.md со статусом Ready for owner acceptance.

Текущий статус: этап 2 ожидает явной приёмки владельца. Не начинать этап 3/production implementation. Остаточные технические решения и ограничения перечислены в пакете приёмки.
