# ADR-017 — Версионируемые каталоги ролей и разрешений

**Статус:** Accepted by owner — 2026-12-18  
**Область:** Identity & Access; физическая модель данных

## Контекст

Физическая модель содержала `iam.role` и `iam.permission` со state-полями, но без lifecycle aggregate allowlist. Необходимо различить изменение конфигурации полномочий и lifecycle пользовательских назначений.

## Решение

1. `iam.role` и `iam.permission` являются версионируемыми configuration reference catalogs, а не самостоятельными lifecycle aggregates.
2. Stable `code` идентифицирует логическую запись; каждая версия — отдельная неизменяемая запись с уникальной парой `(code, version_no)`.
3. Конфигурационные состояния `Draft`, `Active`, `Deprecated`, `Retired` управляют пригодностью версии и не образуют lifecycle state machine агрегата.
4. Для каждого `code` одновременно активна не более одной версии. Активация — контролируемая и аудируемая команда Identity & Access.
5. Изменение роли, включая состав разрешений, создаёт новую версию роли. `role_permission` привязан к конкретной версии роли и точным версиям разрешений; неявное следование `latest` запрещено.
6. Исторические версии сохраняются. `Deprecated`/`Retired` версии не используются для новых назначений, но остаются разрешимыми для истории и аудита.
7. `access_grant` отдельно фиксирует target version; отзыв grant — отдельная команда.
8. `role` и `permission` не добавляются в `iam.state_transition` aggregate_kind allowlist.

## Альтернативы

- Immutable reference vocabularies without versions.
- Standalone lifecycle aggregates for roles and permissions.
- Versioned configuration reference catalogs (выбрано).

## Последствия и ограничения

Нужны immutable version records, controlled activation, audit trail, explicit grant version pinning and contract tests. Решение не выбирает identity provider и не закрывает permissions matrix, scopes, delegation, MFA, policy assignment semantics или runtime enforcement.

## Связанные документы

- `docs/architecture/ADR/README.md`
- `docs/data-model/PHYSICAL_DATA_MODEL.md`
- `docs/data-model/PHYSICAL_DATA_DICTIONARY.md`
- `docs/data-model/PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md`
- ADR-010
