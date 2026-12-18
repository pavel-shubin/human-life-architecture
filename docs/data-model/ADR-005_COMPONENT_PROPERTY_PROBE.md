# ADR-005 bounded component property probe

**Run:** P07-ADR005-COMPONENT-PROPERTY-001  
**Status:** PASS — component-level only  
**Environment:** Python 3.13.5; Mistune 3.2.1; Bleach 4.1.0  
**Seed:** 20261218

## Results

- 200 deterministic generated Markdown inputs parsed twice; AST outputs were stable (400 assertions).
- 20 hostile HTML/URL samples sanitized and inspected for active/disallowed markup, event-handler attributes and unsafe URL attributes (20 assertions).
- Total: **420 assertions, 0 failures**.
- Input corpus SHA-256: `5dae6a6333d614d6f8677ddb506e0772ea651d703837b9f75a1ef9ea595e86f5`.
- Sanitized output corpus SHA-256: `e7d7f424e2e6ddf331ed9eb928fc52257c354d0c9a25e75804d2382971fd54e2`.

## Evidence boundary

This is a bounded deterministic component probe. It does **not** exercise the A/B/C serializers, renderer integration, a property-testing framework or external fuzz engine. It is not XSS certification and does not establish production security. Serializer-linked hostile-content coverage, migration/backward-compatibility chains and editorial ergonomics remain open. F-01 was not used.

## Machine result

```json
{
  "run": "P07-ADR005-COMPONENT-PROPERTY-001",
  "status": "PASS",
  "seed": 20261218,
  "iterations": 200,
  "markdown_parser_cases": 200,
  "hostile_sanitizer_cases": 20,
  "assertions": 420,
  "failures": [],
  "python": "3.13.5",
  "mistune": "3.2.1",
  "bleach": "4.1.0",
  "input_corpus_sha256": "5dae6a6333d614d6f8677ddb506e0772ea651d703837b9f75a1ef9ea595e86f5",
  "sanitized_output_corpus_sha256": "e7d7f424e2e6ddf331ed9eb928fc52257c354d0c9a25e75804d2382971fd54e2",
  "limitations": [
    "Does not exercise ADR-005 A/B/C serializers or renderer integration.",
    "Does not prove XSS safety or production security.",
    "No property-based framework or external fuzz engine; deterministic bounded generator only."
  ]
}
```
