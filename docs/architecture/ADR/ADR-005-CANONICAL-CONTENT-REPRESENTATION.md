# ADR-005 — Canonical Content Representation

**Document:** AZH-ADR-005  
**Version:** 0.1.0  
**Date:** 2026-12-18  
**Status:** Proposed — owner decision required; no format selected  
**Decision owner:** Project owner

## 1. Context

The logical model requires exactly one canonical body per content revision. A revision becomes immutable after freeze; edits create a new revision. HTML, search documents and public read models are derived and rebuildable. Import/export round-trip must preserve supported structure, links, author markers and metadata.

The physical candidate is `content_body(revision_id, format_code, format_version, payload, payload_checksum)`; the physical type of `payload` remains unresolved. PDM §9 lists three candidate families: Markdown with constrained metadata, structured JSON blocks, and a hybrid envelope.

`ARTICLE_CONTENT_POLICY.md` states that each project article's source text is stored as a separate Markdown file and UI rendering is not the sole content store. The owner must confirm whether that rule applies to all platform-managed content or only project-authored articles. It must not silently override the broader Content Management contract.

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

**ADR-005 remains OPEN.** No serializer was implemented or tested; no round-trip evidence exists; no physical payload type is selected. This ADR records the decision framework only. ADR-009, privacy/legal LDM-OPEN-011, authorization and event gates remain independent.

No SQL, DDL, migrations, production code or physical-model acceptance are authorized by this proposal.
