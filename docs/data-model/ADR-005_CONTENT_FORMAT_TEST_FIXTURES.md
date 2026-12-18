# AZH — ADR-005 content-format comparison fixture manifest

**Версия:** 0.4.0  
**Дата:** 2026-12-18  
**Статус:** Draft — fixture/test design plus isolated corpus run 002; canonical format remains unselected  
**Связанные решения:** ADR-005; ARTICLE_CONTENT_POLICY.md (Option D accepted)

## 1. Назначение

Сопоставить три кандидата ADR-005 на одинаковых логических данных: A — Markdown + constrained metadata; B — structured JSON block tree; C — hybrid canonical envelope. Набор разделяет роль материала и его происхождение. Он не выбирает формат, физическую схему или production implementation.

## 2. Fixture manifest

| ID | Материал | Происхождение | Источник / подготовка | Ожидаемая область правила |
|---|---|---|---|---|
| F-01 | Длинная философская статья с YAML front matter, заголовками, списками, ссылками и author markers | Существующий материал прототипа AZH; происхождение и разрешение на использование должны быть подтверждены | `prototype/v0.6.1/content/books/01-philosophy/part-01/chapter-01/01-01-concept-of-human.md` | Кандидат на редакционную статью; сохранить исходный файл и проверить metadata, порядок, структуру и author markers |
| F-02 | Импортированная статья, принятая в канонический редакционный корпус | Внешний импорт | Создать synthetic article с import provenance, editorial acceptance и revision identity | После принятия действует отдельный Markdown source-file rule; импортный оригинал сохраняется, если это требуется исходным форматом/правами |
| F-03 | Внешняя авторская статья после редакционной обработки | Внешний автор | Synthetic article с attribution, citations, editorial changes и новой revision identity | После обработки и включения в корпус действует правило статьи; авторство и история изменений сохраняются |
| F-04 | Материал с нативным не-Markdown форматом | Внешний источник | Synthetic HTML или другой фиксированный non-Markdown artifact; сохранить исходные байты и checksum | Оригинал обязателен к сохранению; Markdown не может его заменить |
| F-05 | Комментарий/сообщение пользователя и структурированная запись | Пользовательский ввод / система | Synthetic boundary fixtures без реальных персональных данных | ARTICLE_CONTENT_POLICY не требует отдельного Markdown-файла; действует контракт соответствующего типа данных |
| F-06 | Необработанный внешний файл до editorial acceptance | Внешний источник | Synthetic raw/quarantined source; можно использовать копию F-04 | Правило канонической статьи не применяется автоматически; действует контракт импорта и применимая privacy/legal policy |

F-01 — единственная существующая content fixture, обнаруженная в текущем репозитории. Её использование условно: до тестирования подтвердить provenance и разрешение. F-02..F-06 должны быть синтетическими; не приписывать вымышленным фикстурам реальное происхождение AZH.

## 3. Общая семантика фикстур

Для каждой статьи подготовить expected-semantics manifest, независимый от A/B/C:
- stable article/revision identity, title, locale and editorial status;
- ordered block IDs, block types, nesting and parent-child order;
- prose, headings, lists, quotations, tables and footnotes where supported;
- citations, stable author markers, internal/external links;
- media references and captions;
- metadata and provenance;
- source artifact identity/checksum where an original file exists;
- explicit relation between source original, canonical candidate serialization and rendered output.

F-05/F-06 дополнительно фиксируют, какие требования article policy к ним **не применимы**.

## 4. Comparative protocol

Run identical logical fixtures through isolated serializers:
- **A:** Markdown body + constrained versioned metadata envelope and explicit extension grammar.
- **B:** versioned JSON block tree with stable block IDs and typed inline nodes.
- **C:** versioned hybrid envelope with stable block IDs, typed structural nodes and constrained Markdown prose leaves.

Для каждого прогона записывать версии инструментов/библиотек, конфигурацию, input/output checksums, измеренное время, warnings, failures и review notes. Первичное сравнение не требует production DB или внешних сервисов.

## 5. Required assertions

1. **Semantic round-trip:** import → candidate canonical form → export/import preserves meaning and supported structures.
2. **Identity/order/nesting:** stable IDs, order, parent-child relationships and revision identity survive.
3. **Reference preservation:** citations, author markers, links, locale, media references and metadata survive without silent rewriting.
4. **Source-original preservation:** F-04/F-06 native source artifacts remain byte-identical; Markdown derivative is explicitly derived and never replaces the original.
5. **Policy boundary:** F-02/F-03 become subject to article Markdown source rule only after editorial acceptance; F-05/F-06 do not acquire it merely because they are stored by the platform.
6. **Determinism:** repeated serialization of identical input under pinned versions produces byte-identical output or documented canonical equivalence.
7. **Safe rendering:** HTML/script injection, unsafe URLs, malformed markup and unsupported extensions are rejected or safely rendered under a documented allowlist.
8. **Malformed/unknown versions:** fail safely or preserve opaque source under an explicit compatibility path; never silently drop content.
9. **Migration:** demonstrate at least one format/schema-version migration and backward compatibility in the isolated harness.
10. **Review ergonomics:** compare diff readability, merge-conflict behavior and separation of content changes from metadata/structure changes.

## 6. Decision record template

For each candidate and fixture record Pass/Fail/Not Applicable, evidence link, defect ID, severity, semantic loss, workaround, operational/editorial cost and unresolved risk. Never aggregate away a failure affecting citations, attribution, source preservation or stable identity.

The final ADR-005 recommendation weighs semantic fidelity, authoring ergonomics, deterministic rendering, migration complexity, validation, portability, reviewability and implementation burden. The owner selects the canonical representation only after reviewing measured evidence.

## 7. Current evidence status

- Fixture categories and assertions: **specified**.
- F-01 source path: **located**; provenance/permission to use as fixture not yet confirmed.
- F-02..F-06: **synthetic fixtures created in `docs/data-model/fixtures/adr005/` and read back successfully**.
- Isolated A/B/C prototype harness: **executed once on one synthetic logical document; not production-ready**.
- Option A round-trip: **failed** on Markdown link syntax and nested paragraph reconstruction; defect recorded.
- Options B/C round-trip: **passed** on the single synthetic logical document.
- Determinism, limited safe-rendering, malformed JSON, synthetic migration and boundary assertions: **executed with stated limitations**.
- Actual F-02..F-06 corpus-wide serializer comparison: **not executed**; F-01 provenance/permission remains unconfirmed.
- ADR-005: **Open**; PM-AUD-011: **Open**.
- No payload type, physical schema, SQL, DDL or migration is selected or authorized.


## 8. Created synthetic fixture artifacts — 2026-12-18

- F-02: `fixtures/adr005/F-02-imported-editorial-article.md` — imported and editorially accepted article.
- F-03: `fixtures/adr005/F-03-external-editorially-processed-article.md` — external-author article after editorial revision.
- F-04: `fixtures/adr005/F-04-native-html-original.html` (native original) plus `fixtures/adr005/F-04-native-html-editorial-representation.md` (Markdown article representation); both must remain linked, and the HTML original must not be overwritten.
- F-05: `fixtures/adr005/F-05-non-article-boundary.json` — comment and structured record boundary controls.
- F-06: `fixtures/adr005/F-06-raw-external-source.html` — raw/quarantined non-Markdown source before editorial acceptance.

F-02..F-06 are synthetic test artifacts, not real user or external-author content. F-01 remains a real prototype sample pending provenance/permission confirmation. These files are fixtures only; candidate serializers and executable tests remain unimplemented.

F-04 is explicitly a dual-artifact accepted-article case: the Markdown editorial source is required by the article policy, while the native HTML original is retained as an additional immutable source artifact.


## 9. Isolated prototype run 001 — 2026-12-18

See [ADR-005_COMPARISON_RUN_001.md](ADR-005_COMPARISON_RUN_001.md). One synthetic semantic document was passed through A/B/C prototype serializers. B and C preserved the tested object; A lost Markdown link syntax and nested paragraph structure. This is a concrete defect in the current A prototype, not a final rejection of the Markdown option. Limited tests do not establish production readiness or close PM-AUD-011. The actual F-02..F-06 files were syntax/boundary inspected separately but not all processed through A/B/C.

## 10. Fixture syntax checks and limited comparison run — 2026-12-18

F-02/F-03/F-04 YAML front matter and Markdown bodies parsed with PyYAML 6.0.3 and Mistune 3.2.1; F-05 JSON parsed; F-06 quarantine marker checked; F-04 native HTML local read-only copy checksum stability checked. These are syntax/boundary checks only. A/B/C serializer execution over the complete F-02..F-06 corpus remains outstanding. One synthetic semantic model was run through a temporary prototype harness: B/C passed; A lost a Markdown link and nested paragraph. Full evidence and limitations: ADR-005_COMPARISON_RUN_001.md 0.2.0. F-01 remains excluded pending provenance/permission.

## 11. Full synthetic corpus comparison run 002 — 2026-12-18

- Added a nested paragraph inside the first ordered-list item of F-03 to exercise the previously observed Option A nested-structure defect.
- Implemented a reproducible isolated harness in `docs/data-model/adr005-harness/`: serializer source, pinned requirements, README and machine-readable results.
- Executed all five synthetic fixtures F-02..F-06 through A/B/C: 15/15 round-trips passed; 51 assertions; zero failures.
- Option A now preserves the exact Markdown body with constrained YAML front matter rather than reconstructing Markdown from a lossy AST. B/C validate typed block trees against the preserved Markdown source leaf.
- F-04 native HTML original was preserved byte-for-byte through all candidate round-trips; F-06 raw/quarantined HTML remained opaque and preserved.
- Additional checks: author marker, links, nested list paragraph, article-policy boundaries, deterministic serialization, one hostile rendering sample, malformed JSON rejection, unknown A version rejection, and a minimal synthetic migration smoke test.
- Full run record: `ADR-005_COMPARISON_RUN_002.md`; machine output: `adr005-harness/run-results.json`.
- Limits: F-01 excluded pending provenance/permission; full grammar/fuzz/security matrix, long migration/backward compatibility and editorial diff/merge study remain outstanding. The migration assertion is a minimal smoke test only.
- ADR-005 remains **Open**; PM-AUD-011 remains **Open**. No candidate is selected or production-ready.
