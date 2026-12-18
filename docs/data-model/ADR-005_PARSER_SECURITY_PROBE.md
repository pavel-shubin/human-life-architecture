# HLA — ADR-005 parser and sanitizer supplementary probe

**Version:** 0.1.0  
**Date:** 2026-12-18  
**Status:** Executed supplementary isolated checks — 29/29 Pass  
**Related:** ADR-005, P07-G01, PM-AUD-011

## Environment

- Python 3.13.5
- Mistune 3.2.1
- PyYAML 6.0.3
- Bleach 4.1.0

## Results

| Suite | Cases | Passed | Failed |
|---|---:|---:|---:|
| Markdown parser grammar/edge samples | 16 | 16 | 0 |
| Hostile HTML/URL sanitization matrix | 12 | 12 | 0 |
| PyYAML SafeLoader object-constructor rejection | 1 | 1 | 0 |
| **Total** | **29** | **29** | **0** |

Markdown cases cover empty input, headings, nested ordered/unordered lists and paragraph, blockquote, fenced code, inline/reference links, autolink, image, raw HTML, multilingual Unicode, CRLF, HTML entities, nested ordered list, soft/hard breaks and escaped markup. The check establishes parser completion and AST production only; it does not assert full grammar semantics or serializer preservation.

The sanitizer matrix checks script, javascript/data/vbscript URLs, event handlers, iframe, SVG onload, style attributes, object/embed, form action, mixed safe/hostile links and encoded javascript protocol. The YAML check confirms that yaml.safe_load rejects a Python object-construction tag.

## Limits and disposition

These are supplementary parser/sanitizer component checks. They do not execute candidate A/B/C serializers, round-trip the five canonical fixtures, fuzz parser state space, establish comprehensive XSS safety, test unknown metadata schemas, validate migrations/backward compatibility or measure editorial ergonomics. No production rendering policy or canonical content format is selected.

ADR-005 remains Open; PM-AUD-011 remains Partially Addressed. F-01 remains excluded pending provenance/permission. No payload type, schema, SQL/DDL or migration is approved.
