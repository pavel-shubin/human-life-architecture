# AZH — безопасность, доверительные границы и deployment profiles

**Документ:** AZH-SEC-DEPLOY · **Версия:** 1.0.0 · **Дата:** 2026-12-17  
**Статус:** Целевой режим и локальная начальная фаза приняты DEC-05.

## 1. Deployment decision

Цель — публичная научно-образовательная платформа (вариант C). На этапах разработки и ранней проверки допустимо локальное размещение. Локальная инсталляция не открывается в Интернет по умолчанию. Публичность продукта не означает публичный доступ к редакционным, административным или персональным данным. Hosting provider, OS/runtime versions и точная сеть остаются Open до этапа 4.

## 2. Deployment profiles

| Профиль | Назначение | Network exposure | Данные и доступ |
|---|---|---|---|
| Local Development | Разработка/индивидуальная проверка | localhost/loopback only; outbound ограничен | Тестовые/обезличенные данные; локальные secrets |
| Local Integration | Интеграционные проверки | Частная контейнерная/локальная сеть; порты наружу не публиковать | Тестовые данные и отдельные учётные записи |
| Private Preview | Ограниченная проверка | VPN/private ingress с TLS; публичная индексация выключена | Ограниченный доступ, аудит и backup |
| Public Production | Целевой продукт | Публичный HTTPS только для public surface; admin/editor за сильной аутентификацией и ограниченным доступом | Разделение public/private данных, аудит и backup |

Профиль выбирается явной конфигурацией и процедурой deployment.

## 3. Trust-boundary diagram

~~~mermaid
flowchart TB
  subgraph T1["TB1 — Untrusted clients / Internet"]
    PUBUSER[Anonymous visitor]
    AUTHUSER[Contributor or editor]
    EXT[External sources]
  end
  subgraph T2["TB2 — Public ingress"]
    WAF[Ingress, TLS, rate limits]
    PUBLIC[Public Experience]
  end
  subgraph T3["TB3 — Privileged application zone"]
    AUTH[Identity and Access]
    EDIT[Editorial Workflow]
    ADMIN[Administration and Audit]
    DOMAIN[Knowledge, Content, Scientific, Graph]
    IMPORT[Import quarantine and staging]
    AI[AI policy gateway]
    SEARCH[Search and Discovery]
  end
  subgraph T4["TB4 — Restricted data zone"]
    DB[(Canonical database)]
    FILES[(Private file storage)]
    AUDIT[(Protected audit records)]
    BACKUP[(Encrypted backup target)]
  end
  subgraph T5["TB5 — External services"]
    AIP[Allowlisted AI provider]
    SCAN[Optional malware scanning]
  end
  PUBUSER --> WAF --> PUBLIC
  AUTHUSER --> WAF --> AUTH
  PUBLIC --> DOMAIN
  PUBLIC --> SEARCH
  AUTH --> EDIT
  EDIT --> DOMAIN
  IMPORT --> FILES
  IMPORT --> DOMAIN
  DOMAIN --> DB
  ADMIN --> AUDIT
  DOMAIN --> AUDIT
  AI --> DOMAIN
  AI -. "allowlist only; minimized data" .-> AIP
  IMPORT -. "scanning policy" .-> SCAN
  DB --> BACKUP
  FILES --> BACKUP
~~~

Диаграмма логическая; сегменты сети, firewall, proxy и backup locations уточняются в deployment design.

## 4. Security principles

### Identity and authorization
- Deny-by-default; server-side authorization на каждой защищённой операции.
- Permissions учитывают action, resource, state, assignment и scope.
- Role membership не обходит resource-level checks.
- Технические и научно-редакционные полномочия — отдельные grants.
- Privileged actions и изменения ролей аудируются.
- Session lifetime, MFA, recovery и identity provider требуют отдельного решения.

### Public/private isolation
- Public endpoints возвращают только явно опубликованные материалы.
- Drafts, reviews, reviewer identities, internal comments, private files, AI prompts и audit records исключены.
- Search snippets, facets, autocomplete, graph projections, caches, exports и sitemaps применяют ту же visibility policy.
- Unpublish/retract/permission changes инвалидируют проекции и кэши; stale index работает fail-closed.
- Public и privileged use cases разделены логически даже в одном монолите.

### Input and file handling
- Markdown, HTML, SVG, ZIP, filenames, metadata, URLs и AI output считаются недоверенными.
- Валидируются schema, encoding, content type и URL schemes.
- HTML sanitization до вывода; безопасный rendering и restrictive CSP.
- ZIP распаковывается в карантине с лимитами size/count/depth/ratio/time; path traversal и link escapes отклоняются.
- Malware scanning — defense-in-depth; состояние сканера фиксируется.
- Secrets не хранятся в content, source files, logs или AI prompts.

### AI boundaries
- External AI transmission disabled by default.
- Allowlist задаёт provider, scenario, data class, purpose, retention и notice/consent.
- Нет прямых DB credentials или unrestricted filesystem access у модели.
- Tool calls используют permissions пользователя и узкие схемы.
- Retrieved text/model output — untrusted; prompt injection не даёт доступ и не авторизует действия.
- Human confirmation обязательна для canonical write; publication только через Editorial Workflow.

### Audit and incidents
- Записываются actor/service, action, target, timestamp, outcome, correlation ID и reason для привилегированных изменений.
- Audit append-oriented и защищён от обычного редактирования/удаления.
- Credentials и лишние персональные данные исключаются из logs.
- Retention, export, access review и incident response определяются до public launch.
- Emergency unpublish аудируется и требует post-incident review.

## 5. Initial threat model

| Threat | Example | Mitigation |
|---|---|---|
| Spoofing | Stolen editor session | MFA-capable auth, secure cookies, session revoke, rate limits |
| Tampering | Import changed after preview | Fingerprint, immutable staging snapshot, version checks, recorded approval |
| Repudiation | Denial of publication action | Protected audit event, actor, timestamp, rationale |
| Information disclosure | Draft in search snippet/cache | ACL-aware index, fail-closed query, cache invalidation, negative tests |
| Denial of service | ZIP bomb, graph query explosion | Resource limits, rate limits, query budgets, timeouts, pagination |
| Elevation of privilege | Admin inherits editorial power | Separation of duties and policy tests |
| Prompt injection | Imported text asks AI to reveal private data | Treat content as data, permission checks, validation, human approval |
| Supply-chain compromise | Vulnerable dependency | Inventory, lockfiles, scanning, reproducible build/update policy |

Это baseline threat model, не завершённый penetration test.

## 6. Data classification

Минимальные классы: Public; Internal; Editorial Confidential; Personal; Restricted Secret. Для каждого класса определяются access, logging, retention, backup и AI-transmission rules. Внешняя передача выключена, если класс и сценарий явно не allowlisted.

## 7. Local-first development controls

- Bind ingress to loopback по умолчанию.
- Не публиковать наружу DB/cache/object storage/admin endpoints/dev tools.
- Использовать synthetic/test data; production data требует отдельного разрешения.
- Secrets вне репозитория; logs redacted.
- Документировать ports, processes, storage paths, startup/shutdown и backup.
- Outbound connections выключены, кроме явно настроенных сценариев.
- Для production локальный backup не является единственной DR-копией; требуется зашифрованная off-device копия, provider/location Open.

## 8. Security acceptance evidence

До этапа 2 задаются архитектурные controls и тесты; runtime evidence выполняется на этапах 5, 10, 14, 15 и 16: anonymous/private negative tests; editor/admin separation; archive boundary tests; sanitizer tests; AI allowlist/permission tests; audit protection; local network exposure; public TLS/ingress/secrets/backup restore.

## 9. Open decisions

Identity provider/MFA/session implementation; hosting/network provider; WAF/rate limiting; retention/privacy/legal policy; backup location; malware scanning provider; CSP/headers/key management. Эти решения не выбраны данным документом.
