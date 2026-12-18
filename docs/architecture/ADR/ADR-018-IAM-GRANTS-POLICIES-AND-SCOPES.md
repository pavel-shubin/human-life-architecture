# ADR-018 — IAM-02: прямые назначения, политики и области доступа

**Статус:** Accepted by owner — 2026-12-18 (IAM-02-OPEN-01..06).  
**Область:** Identity & Access; grants, policy versions, assignments and scope

## Контекст

Физическая модель не различала достаточно строго прямую выдачу полномочия и применение ограничительной политики; не были закреплены exact version pinning, finite scope taxonomy, validity boundaries and authorization-vs-event boundary.

## Решения владельца

1. access_grant pins the exact role or permission version. policy_assignment pins the exact policy version. No implicit floating to latest; any change requires an explicit new grant/assignment or documented migration command.
2. Scope taxonomy is exactly global, module and resource. global requires NULL scope_ref; module uses a registered code from the approved 12-module registry; resource uses a stable typed reference resolved by its owning module. Organization/group/tenant scopes remain excluded.
3. valid_from is inclusive; valid_until is exclusive; NULL valid_until means no scheduled end. Expiry is enforced synchronously at every authorization request, not by a background scheduler.
4. Domain workflow approval does not implicitly create an IAM grant or policy assignment. Only explicit Identity & Access commands mutate IAM-owned grants/assignments.
5. Deny overrides allow. Every applicable mandatory policy constraint must pass. Priority may order evaluation/explanation but cannot override deny.
6. policy_assignment applies constraints to matching requests and never grants a role or permission.
7. Grant revocation, account/session disablement and validity expiry are synchronously enforced at the authorization boundary. Asynchronous events only invalidate downstream caches/projections and are not the security boundary.
8. `Superseded` prevents new assignments but existing active assignments pinned to that exact policy version continue to apply.
9. `Retired` immediately disables the policy version for all requests, including existing active assignments. Authorization fails closed until assignments are explicitly replaced with an eligible version or revoked. No automatic version migration/reassignment is permitted.

## Residual decisions and limits

- IAM-02-OPEN-06 is closed by the owner decision above.
- TR-OPEN-004: service-principal identity/resolver remains open; scope taxonomy portion is resolved.
- Exact capability-to-role/scope matrix, delegation, COI, emergency access, MFA/step-up and event implementation boundary remain open.
- These are design decisions only. No SQL/DDL/migrations, runtime tests or physical-model acceptance are authorized.

## Consequences

Physical field contracts distinguish direct grants from policy assignments; exact versions and scopes are explicit; authorization is evaluated fail-closed on every protected request; asynchronous invalidation cannot preserve revoked access. Superseded versions preserve existing exact-version assignments; Retired versions immediately disable them. Future contract tests are specified but not executed.

## Related documents

- docs/architecture/ADR/README.md
- docs/data-model/IAM_ACCESS_CONTROL_MODEL.md
- docs/data-model/PHYSICAL_DATA_MODEL.md
- docs/data-model/PHYSICAL_DATA_DICTIONARY.md
- docs/data-model/PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md
- docs/data-model/PHYSICAL_LIFECYCLE_STATE_MACHINES.md
- docs/data-model/PHYSICAL_TYPED_REFERENCE_REGISTRY.md
- docs/data-model/PHYSICAL_EVENT_CONTRACTS.md
- docs/architecture/MODULE_CONTRACTS.md
- docs/architecture/WORKFLOWS.md
