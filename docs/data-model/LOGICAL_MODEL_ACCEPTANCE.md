# AZH — пакет проверки и приёмки логической модели данных

**Документ:** AZH-STAGE-03-LOGICAL-MODEL-ACCEPTANCE  
**Версия:** 0.2.0  
**Дата:** 2026-12-17  
**Статус:** Pending owner decisions — не Accepted.

## 1. Объём пакета

- Логическая модель: `docs/data-model/LOGICAL_DATA_MODEL.md`.
- Аудит: `docs/data-model/LOGICAL_MODEL_AUDIT.md`.
- Словарь: `docs/data-model/DATA_DICTIONARY.md`.
- Основание: каталог 1.0.0, аудит каталога 0.2.0, 12 module contracts 1.0.1, 25 FR / 20 NFR и принятые DEC-01..DEC-12.

## 2. Итог проверки

**Статус: Conditional Pass / Pending owner decisions.** Corrective model updates are now recorded in LOGICAL_DATA_MODEL.md 0.2.0 and DATA_DICTIONARY.md 0.1.0.

Положительно проверены:
- 12/12 module ownership boundaries;
- 25/25 FR имеют логическое отображение;
- 20/20 NFR учтены в предметной модели или сквозных механизмах;
- сохранены девять типов узлов и восемь групп отношений;
- каноническая identity отделена от scientific profiles;
- межмодульные записи и проекции имеют владельцев и контракты;
- описаны versioning, provenance, audit, visibility, ACL, lifecycle и orchestration;
- определены основные связи и ограничения.

До финальной приёмки должны быть подтверждены три предметных решения LDM-OPEN-001, LDM-OPEN-003 и LDM-OPEN-013. Их рекомендуемые формулировки уже внесены в модель 0.2.0 и словарь; подтверждение владельца остаётся обязательным. Остальные вопросы получили решение либо формальную deferred disposition с gate.

## 3. Реестр owner decisions

| ID | Предлагаемое решение | Требуется |
|---|---|---|
| LDM-OPEN-001 | K-04 имеет один primary subtype: Claim XOR Hypothesis; смена классификации версионируется без новой Knowledge ID | Подтверждение владельца |
| LDM-OPEN-003 | Argument содержит упорядоченные компоненты Premise/Conclusion; Evidence–Claim — явная связь supports/challenges/qualifies с rationale/provenance; complete Argument требует минимум одну Premise и одну Conclusion | Подтверждение владельца |
| LDM-OPEN-013 | Evidence — одна assessable unit; составное свидетельство представляется Evidence с упорядоченными компонентами/дочерними Evidence; оценка может быть на уровне целого или компонента | Подтверждение владельца |

Решения не изменяют девять типов узлов и восемь групп отношений. Это детализация профилей и научных записей.

## 4. Критерии приёмки логической модели

| ID | Критерий | Evidence | Статус |
|---|---|---|---|
| LMA-ACC-01 | Согласованность 12 модулей и ownership | MODULE_CONTRACTS + audit | Pass |
| LMA-ACC-02 | 25 FR покрыты логическими сущностями/процессами | Requirements traceability + audit | Pass |
| LMA-ACC-03 | 20 NFR учтены предметной/сквозной моделью | Requirements traceability + audit | Pass |
| LMA-ACC-04 | Девять типов узлов и восемь групп неизменны | Catalog + model | Pass |
| LMA-ACC-05 | Кардинальности, optionality и endpoint rules однозначны | Logical model 0.2.0 + corrected ER views | Pass (documentary) |
| LMA-ACC-06 | Identity/profile boundaries K-04/K-07/K-08 непротиворечивы | Owner decisions + model | Pending |
| LMA-ACC-07 | Citation, argument, evidence and temporal semantics defined | Owner decisions + model | Pending |
| LMA-ACC-08 | Submission exact snapshot and audit actor model explicit | Model 0.2.0 + audit | Pass (documentary) |
| LMA-ACC-09 | Content hierarchy, media/localization and progress history boundaries explicit | Model 0.2.0 + dictionary 0.1.0 | Pass (documentary) |
| LMA-ACC-10 | Privacy/retention unresolved policy has explicit gate | Audit + backlog | Pass with deferred policy |
| LMA-ACC-11 | ER diagrams agree with text and dictionary | Static/model audit | Pass (static consistency; renderer not run) |
| LMA-ACC-12 | No physical schema/DDL prematurely created | Repository review | Pass |
| LMA-ACC-13 | Owner explicitly accepts logical model | Owner statement | Pending |

## 5. Ограничения evidence

Это документарная/модельная приёмка. Она не подтверждает:
- реализацию схемы или модулей;
- исполнение ограничений БД и конкурентных транзакций;
- runtime API/contract tests;
- security penetration test;
- WCAG 2.2 AA certification;
- нагрузочные или backup/restore tests.

## 6. Условия перехода к физической модели

Переход разрешён только после:
1. подтверждения owner decisions LDM-OPEN-001/003/013;
2. обновления LOGICAL_DATA_MODEL и DATA_DICTIONARY;
3. повторного аудита и read-back всех артефактов;
4. статуса Passed по логическим критериям LMA-ACC-01..12;
5. явной приёмки владельцем.

После этого можно готовить физическую модель-кандидат, сравнивать форматы канонического контента по ADR-005, определять constraints/indexes и migration/test design. До этого SQL/DDL/миграции не создавать.
