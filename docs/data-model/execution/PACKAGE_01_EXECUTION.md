# Package 1 — Content format and safe canonical content

**Status:** IN_PROGRESS  
**Gate / traceability:** P07-G01; ADR-005; PM-AUD-011  
**Baseline:** Package 0 merge `2699d609f1de2bdc0a4d25e7aec5e76bb798f36c`  
**Branch:** `stage-03/package-01-content`

## Execution scope
1. Reconcile ADR-005 candidates, fixtures F-02..F-06 and existing synthetic evidence; keep F-01 excluded pending provenance/permission.
2. Extend deterministic/property/fuzz cases for nested Markdown, metadata, malformed/unknown fields, Unicode, boundaries and stable serialization.
3. Exercise serializer → sanitizer → renderer paths for hostile HTML/SVG, attributes, URL schemes, links, images, nested blocks and code.
4. Test native-original preservation, versioned schema evolution, import/export, migration chains, interrupted/invalid/repeated migration and rollback on synthetic fixtures.
5. Compare repeatable editorial diff/merge scenarios; publish trade-offs without selecting A/B/C.

## Current blockers / owner gates
F-01 provenance/permission; explicit owner selection of canonical content format.

## Evidence discipline
- Record pinned environment, versions, commands, exit codes, raw machine-readable output and a human-readable interpretation.
- Separate design evidence, synthetic tests, test doubles, real adapters and runtime evidence.
- A blocked/unavailable runtime is not a pass.
- Do not close the gate or infer owner decisions from candidate inventories.
- No production SQL, DDL, ORM schema, migrations or provisioning. The physical model remains Draft and the physical audit remains NOT PASSED.

## Completion record
Pending execution. Update this section with evidence IDs, exact commands, results, audit disposition and source read-back; do not mark COMPLETE until all package acceptance criteria are met or a bounded disposition is explicitly accepted.
