# ADR-005 isolated serializer harness

## Purpose and scope

This is a test-only harness for comparing the ADR-005 candidates:
- A — Markdown body with constrained YAML front matter; opaque non-Markdown source bytes are retained separately.
- B — typed JSON block tree with an exact Markdown source leaf.
- C — hybrid envelope with typed block structure and constrained Markdown prose leaves.

It uses only synthetic fixtures F-02..F-06. F-01 is deliberately excluded pending provenance and permission confirmation. No production schema, database, migration, external service or real user content is used.

## Run

From this directory, with Python 3.13:

```bash
python -m pip install -r requirements.txt
python serializer_harness.py
```

The harness reads the canonical fixture files from `../fixtures/adr005/` and writes `run-results.json` beside the script. It exits non-zero on a failed assertion.

## Evidence boundaries

The run checks round-trip equality for each of five fixtures through all three candidates, deterministic output, author-marker/link preservation, native source byte preservation, quarantine/policy boundaries, one hostile-rendering sample, malformed JSON rejection, unknown Option A version rejection and a minimal synthetic v1→v2 identity/content migration smoke test.

The migration check is deliberately minimal; it is not a compatibility suite or a production migration. Safe-rendering coverage is one test sample, not a security certification. No property-based/fuzz tests, broad malformed-Markdown corpus, performance benchmark, or human diff/merge ergonomics study is included.

The harness is experimental evidence only. A/B/C are not selected and none is production-ready by this run.
