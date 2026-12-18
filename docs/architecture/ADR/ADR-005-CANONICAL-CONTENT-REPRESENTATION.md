# ADR-005 — Canonical Content Representation

**Document:** AZH-ADR-005  
**Version:** 0.4.1  
**Date:** 2026-12-18  
**Status:** Proposed — article-policy scope accepted; synthetic corpus run 002 passed; canonical format decision pending  
**Decision owner:** Project owner

## 1. Context

The logical model requires exactly one canonical body per content revision. A revision becomes immutable after freeze; edits create a new revision. HTML, search documents and public read models are derived and rebuildable. Import/export round-trip must preserve supported structure, links, author markers and metadata.

The physical candidate is `content_body(revision_id, format_code, format_version, payload, payload_checksum)`; the physical type of `payload` remains unresolved. PDM §9 lists three candidate families: Markdown with constrained metadata, structured JSON blocks, and a hybrid envelope.

`ARTICLE_CONTENT_POLICY.md` requires a separate Markdown source file for every article in the canonical AZH editorial corpus, regardless of origin: AZH-authored, imported and accepted into the corpus, or externally authored and editorially processed. It does not apply by default to raw external source files, arbitrary user messages, comments/discussions, technical records, metadata or structured platform data. Where Markdown is unsuitable for the source format, the original file is retained and is not replaced by a Markdown conversion. The owner approved this scope (Option D) on 2026-12-18. This policy defines the article corpus boundary; it does not preselect the canonical representation for every content type governed by the broader Content Management contract.

Constraints: one canonical serialization per revision; stable block identity/order; nested structure; citations, author markers, links, localization, media references and metadata; deterministic safe rendering; versioned format/schema evolution; useful diff/review; controlled validation. No PostgreSQL-specific payload type is selected here; ADR-009 remains independent.

## 2. Candidate options

### A — Markdown canonical payload + constrained metadata

One Markdown document is canonical; a versioned metadata envelope carries document metadata and stable identifiers where required. A constrained extension grammar defines citations, author markers, media references and structures not reliably represented by plain Markdown.

- Advantages: human-readable, strong Git diff/review, portable, aligns most directly with the current article Markdown-file policy.
- Risks: stable block IDs and nested typed structures require extensions; parser/renderer differences can damage round-trip fidelity; tables/footnotes/citations may depend on dialect-specific syntax; metadata/body synchronization can become fragile.

### B — Structured JSON block tree

One versioned JSON document is canonical. It contains ordered typed blocks, stable block IDs, nested children, typed inline nodes and explicit metadata. Markdown is import/export only.

- Advantages: explicit schema, block identity/order/nesting, strong validation, predictable machine transformations.
- Risks: less ergonomic for long-form human editing and Git review; merge conflicts can be noisy; editor tooling and migrations are demanding; requires scope clarification against the Markdown-file policy.

### C — Hybrid canonical block envelope with Markdown text leaves

One versioned structured envelope is canonical. It stores an ordered block tree with stable IDs and typed metadata; prose-bearing leaf blocks use constrained Markdown. Structured blocks represent constructs requiring explicit semantics. HTML remains derived. Markdown export is a projection, not a second source of truth.

- Advantages: combines readable prose with stable typed structure; supports precise structured round-trip; retains Markdown authoring/export path while keeping one canonical serialization.
- Risks: highest schema/editor complexity; ownership boundary between Markdown parsing and typed semantics must be explicit; careless implementation can create two sources of truth; schema migration and compatibility tests are required.

## 3. Comparative assessment

| Criterion | A — Markdown | B — JSON tree | C — Hybrid |
|---|---|---|---|
| Long-form authoring | Strong | Weak without editor | Strong for prose blocks |
| Stable block IDs/order | Extension-dependent | Native | Native |
| Nested typed structure | Limited/extensions | Strong | Strong |
| Citations/author markers | Custom syntax | Typed nodes | Typed nodes + Markdown leaves |
| Localization | Metadata/conventions | Explicit schema | Explicit schema |
| Import/export | Strong, dialect-sensitive | Requires adapters | Requires adapters; Markdown export possible |
| Diff/review | Strong | Noisy unless canonicalized | Moderate/strong if deterministic |
| Validation | Parser + extension rules | Strong schema validation | Schema + Markdown validation |
| Safe rendering | Sanitizer + extension allowlist | Typed renderer + sanitizer | Typed renderer + Markdown sanitizer |
| Migration complexity | Medium | High | High |
| Alignment with article policy | Strongest | Requires scope clarification | Compatible if Markdown is authoring/export |

This is qualitative analysis only, not benchmark or round-trip evidence.

## 4. Provisional recommendation

Option C is recommended for owner review if the platform must support long-form Markdown-authored prose and stable block-level semantics. It provides one canonical envelope and avoids ad hoc Markdown syntax for every structured feature.

Option A is preferable if Markdown-file storage is mandatory for all canonical content and the supported feature set can be expressed in a constrained Markdown dialect plus metadata.

Option B is preferable if strict machine-readable structure and editor transformations outweigh direct source readability and Git diff ergonomics.

No option is selected by this ADR. The recommendation is not approval and does not authorize payload typing, DDL or migrations.

## 5. Required evidence package

1. Confirm the scope of `ARTICLE_CONTENT_POLICY.md`: all platform content or project-authored articles only.
2. Define representative fixtures: headings, paragraphs, nested lists, tables, citations, author markers, links, footnotes, code, media references, localization and unknown/future block types.
3. Define semantic-equivalence rules for round-trip; distinguish preserved meaning/structure from byte-identical serialization.
4. Implement isolated reference serializers/import-export adapters for candidate options without changing production storage.
5. Run round-trip tests on identical fixtures; compare stable IDs, order, nesting, citations, author markers, links, metadata, locale and media references.
6. Test malformed input, unsupported extensions, unknown block versions, sanitization and safe rendering.
7. Test deterministic serialization, diff/review, schema migration and backward compatibility.
8. Record measured results, defects, trade-offs and owner decision.

## 6. Acceptance criteria

- Exactly one canonical representation is selected and versioned.
- Every supported fixture survives import/export with semantic equivalence and no lost references/metadata.
- Stable block IDs/order and nested structure survive round-trip.
- Unsupported or malformed content fails safely or is preserved opaquely under an explicitly approved compatibility rule; it is never silently dropped.
- Rendering is deterministic for a pinned renderer/schema version and sanitizes unsafe markup.
- Migration/compatibility behavior is demonstrated for at least one schema-version change.
- Owner explicitly accepts the decision; LDM, PDM, dictionary, module contracts, import/export and tests are synchronized.

## 7. Current disposition

**ADR-005 remains OPEN.** Run 001 is retained as historical defect evidence. Run 002 (ADR-005_COMPARISON_RUN_002.md) passed all 15 A/B/C round-trips across synthetic F-02..F-06 with 51 assertions and zero failures; Option A now preserves exact Markdown body plus constrained YAML metadata, including the F-03 nested paragraph case. The harness and machine results are committed under docs/data-model/adr005-harness/. F-01 remains excluded pending provenance/permission. Broader grammar/fuzz/security coverage, full migration/backward compatibility and human editorial diff/merge evidence remain incomplete. No physical payload type is selected. ADR-009, privacy/legal LDM-OPEN-011, authorization and event gates remain independent.

No SQL, DDL, migrations, production code or physical-model acceptance are authorized by this proposal.


## 8. Owner decision — ARTICLE_CONTENT_POLICY scope (2026-12-18)

**Accepted scope: Option D.** The separate Markdown source-file rule applies to every article admitted to the canonical AZH editorial corpus, regardless of origin. It excludes raw external sources, arbitrary user-generated messages/comments/discussions, technical records, metadata and structured data. Where Markdown is unsuitable for a source format, retain the original file; a Markdown representation must not replace it. This decision resolves the policy-scope ambiguity only. It does not select A/B/C, define the physical `payload` type, or close ADR-005.

## 9. Evidence-gate work plan after scope clarification

The comparative test corpus must distinguish content role from provenance and include: (1) AZH-authored long-form article; (2) imported article admitted to the editorial corpus; (3) externally authored article after editorial processing; (4) source material whose native format is not Markdown; (5) non-article platform content such as notes/comments or structured records, to verify that the article policy is not incorrectly imposed on it. For each eligible fixture, record source artifact identity/checksum, candidate serialization, format/schema version, stable block identity/order, nesting, citations/author markers, links, localization, media references and metadata.

Run identical fixtures through isolated candidate serializers for A (Markdown + constrained metadata), B (JSON block tree) and C (hybrid envelope). Compare semantic round-trip, preservation of original non-Markdown source artifacts, deterministic serialization, safe rendering, malformed/unknown-version behavior, diff/review ergonomics and one schema-version migration. Unsupported content must fail safely or remain opaquely preserved under an explicit compatibility rule; no silent loss or forced conversion is acceptable. The test harness and serializers are not yet implemented; no results are claimed. First prepare and validate the fixture manifest and test protocol, then execute comparative tests in an isolated non-production harness. ADR-009 remains separate; no payload storage type or DDL is selected.

Fixture manifest and test protocol: `docs/data-model/ADR-005_CONTENT_FORMAT_TEST_FIXTURES.md` 0.1.0. It distinguishes corpus articles by editorial admission, native non-Markdown originals and non-article boundary controls. F-01 is an existing prototype article whose provenance/permission remains to be confirmed; F-02..F-06 are synthetic fixtures not yet created. The root `ARTICLE_CONTENT_POLICY.md` is normative; the copy under `prototype/v0.6.1/` is an immutable historical snapshot, not the current policy.


The Option D rule requires a separate Markdown editorial-source file for every article admitted to the corpus. If the native source is non-Markdown, retain that original as an additional source artifact; the Markdown editorial representation does not overwrite or replace it. F-04 in the fixture manifest exercises this exact dual-artifact case.


## 10. Isolated prototype comparison — 2026-12-18

Run 001 provides limited executable evidence on one synthetic logical document. Candidate B (JSON block tree) and C (hybrid envelope) round-tripped the tested model; candidate A (Markdown + constrained metadata) did not preserve a Markdown link and a nested paragraph in the prototype. This result identifies a repair requirement for A and is not sufficient to select B or C. F-02..F-06 were inspected and parsed/boundary-checked separately, but not executed as a full corpus through all three candidates. F-01 remains excluded pending provenance/permission. The canonical format remains unselected; PM-AUD-011 remains Open; no production payload type, SQL, DDL or migration is authorized.

## 11. Full synthetic corpus run 002 — 2026-12-18

The reproducible isolated harness in `docs/data-model/adr005-harness/` was executed against F-02..F-06. Result: 15/15 fixture/candidate round-trips passed (A/B/C × five fixtures), 51 assertions, zero failures. Python 3.13.5, PyYAML 6.0.3, Mistune 3.2.1 and Bleach 4.1.0 were used. Candidate A stores the exact Markdown body with constrained YAML front matter; B and C preserve typed AST plus the source Markdown leaf. F-04's native HTML original and F-06's quarantined HTML were preserved byte-identically.

This evidence is bounded to synthetic fixtures and the assertions in `ADR-005_COMPARISON_RUN_002.md`. The migration check is a minimal smoke test, safe rendering uses one hostile sample, and no fuzz/property tests, comprehensive security matrix, long compatibility chain or human diff/merge study has been performed. The run does not select a candidate or establish production readiness. F-01 remains excluded. ADR-005 and PM-AUD-011 remain Open/Partially Addressed respectively; no payload type, SQL, DDL or production migration is authorized.


## P-07.3 supplementary parser/sanitizer evidence — 2026-12-18

A supplementary isolated component probe passed 29/29 checks on Python 3.13.5, Mistune 3.2.1, PyYAML 6.0.3 and Bleach 4.1.0: 16 Markdown grammar/edge samples produced ASTs; 12 hostile HTML/URL sanitizer cases passed the configured allowlist checks; PyYAML SafeLoader rejected a Python object-construction tag. Artifacts: `docs/data-model/ADR-005_PARSER_SECURITY_PROBE.md`, `docs/data-model/adr005-harness/parser_security_probe.py`, and `parser-security-run.json`.

This is not an A/B/C serializer round-trip, comprehensive Markdown grammar validation, property/fuzz test, XSS certification, migration/backward-compatibility test or editorial ergonomics study. ADR-005 remains Open; F-01 remains excluded pending provenance/permission; no canonical format or physical payload type is selected.


## P-07.5 execution checkpoint 001 — 2026-12-18

### WS-1 — ADR-005 component evidence
- Added `adr005-harness/component_property_probe.py`, machine result `component_property-run.json`, and `ADR-005_COMPONENT_PROPERTY_PROBE.md`.
- Executed bounded deterministic component probe: seed 20261218; Python 3.13.5; Mistune 3.2.1; Bleach 4.1.0.
- 200 generated Markdown inputs were parsed twice with stable AST outputs (400 assertions); 20 hostile HTML/URL cases were sanitized and inspected (20 assertions): **420 assertions, 0 failures**.
- Input corpus SHA-256: `5dae6a6333d614d6f8677ddb506e0772ea651d703837b9f75a1ef9ea595e86f5`; sanitized output corpus SHA-256: `e7d7f424e2e6ddf331ed9eb928fc52257c354d0c9a25e75804d2382971fd54e2`.
- Evidence is component-level only: it does not execute A/B/C serializers, renderer integration, property-testing framework/external fuzz engine, migration chains or editorial ergonomics. It is not XSS certification. F-01 remains excluded.
- ADR-005 remains Open; no format selected; PM-AUD-011 remains Partially Addressed.

### WS-6 — environment capability recheck
- Current execution environment: Python 3.13.5, Node.js 22.16.0; PyYAML, Mistune, Bleach, pytest and SQLAlchemy are importable.
- Hypothesis, psycopg/psycopg2, PostgreSQL binaries/server/client, Docker/Podman and Mermaid CLI are not available.
- PostgreSQL full-model validation, PostgreSQL/SQLite comparison and actual Mermaid rendering remain blocked. SQLite probes remain synthetic engine-behavior evidence only; no engine is selected.

### Integrated disposition
- WS-2 resolver test doubles, WS-3 additional IAM boundary tests, WS-4 owner event decision reconciliation and WS-5 corpus/ACL oracle implementation remain to execute.
- No owner decision, event schema/edge, role/capability mapping, workload baseline, legal policy, engine or content format was inferred.
- No gate closed. Physical audit remains **NOT PASSED**; Stage 3 remains **In Progress**. No SQL/DDL/migrations or physical-model acceptance.


## P-07.5 execution checkpoint 001 — 2026-12-18

### WS-1 — ADR-005 component evidence
- Added `adr005-harness/component_property_probe.py`, machine result `component_property-run.json`, and `ADR-005_COMPONENT_PROPERTY_PROBE.md`.
- Executed bounded deterministic component probe: seed 20261218; Python 3.13.5; Mistune 3.2.1; Bleach 4.1.0.
- 200 generated Markdown inputs were parsed twice with stable AST outputs (400 assertions); 20 hostile HTML/URL cases were sanitized and inspected (20 assertions): **420 assertions, 0 failures**.
- Input corpus SHA-256: `5dae6a6333d614d6f8677ddb506e0772ea651d703837b9f75a1ef9ea595e86f5`; sanitized output corpus SHA-256: `e7d7f424e2e6ddf331ed9eb928fc52257c354d0c9a25e75804d2382971fd54e2`.
- Evidence is component-level only: it does not execute A/B/C serializers, renderer integration, property-testing framework/external fuzz engine, migration chains or editorial ergonomics. It is not XSS certification. F-01 remains excluded.
- ADR-005 remains Open; no format selected; PM-AUD-011 remains Partially Addressed.

### WS-6 — environment capability recheck
- Current execution environment: Python 3.13.5, Node.js 22.16.0; PyYAML, Mistune, Bleach, pytest and SQLAlchemy are importable.
- Hypothesis, psycopg/psycopg2, PostgreSQL binaries/server/client, Docker/Podman and Mermaid CLI are not available.
- PostgreSQL full-model validation, PostgreSQL/SQLite comparison and actual Mermaid rendering remain blocked. SQLite probes remain synthetic engine-behavior evidence only; no engine is selected.

### Integrated disposition
- WS-2 resolver test doubles, WS-3 additional IAM boundary tests, WS-4 owner event decision reconciliation and WS-5 corpus/ACL oracle implementation remain to execute.
- No owner decision, event schema/edge, role/capability mapping, workload baseline, legal policy, engine or content format was inferred.
- No gate closed. Physical audit remains **NOT PASSED**; Stage 3 remains **In Progress**. No SQL/DDL/migrations or physical-model acceptance.
