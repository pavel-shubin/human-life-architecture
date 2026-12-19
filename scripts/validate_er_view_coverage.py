#!/usr/bin/env python3
"""Check that every entity named in the compact physical ER views exists in the ER registry.

The views are intentionally compact: this check does not require every registry
table to appear as a diagram node. It verifies exact node-to-registry naming,
unique registry inventory IDs, and reports the intentional omissions.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VIEWS = ROOT / "docs/data-model/PHYSICAL_ER_VIEWS.md"
REGISTRY = ROOT / "docs/data-model/PHYSICAL_ER_REGISTRY.md"
FENCE = re.compile(r"^\x60\x60\x60mermaid[ \t]*\r?\n(.*?)^\x60\x60\x60[ \t]*$", re.MULTILINE | re.DOTALL)
TABLE = re.compile(r"^\|\s*`?([a-z][a-z0-9_]*\.[a-z][a-z0-9_]*)`?\s*\|", re.MULTILINE)
EDGE = re.compile(r"^\s*([A-Z][A-Z0-9_]*)\s+([|o{}]+--[|o{}]+)\s+([A-Z][A-Z0-9_]*)\s*:", re.MULTILINE)


def main() -> int:
    view_text = VIEWS.read_text(encoding="utf-8")
    registry_text = REGISTRY.read_text(encoding="utf-8")
    er_blocks = [block for block in FENCE.findall(view_text) if block.strip().startswith("erDiagram")]
    if not er_blocks:
        print("ERROR: no erDiagram Mermaid blocks found.", file=sys.stderr)
        return 2

    registry_tables = TABLE.findall(registry_text)
    if not registry_tables:
        print("ERROR: no schema-qualified table rows found in PHYSICAL_ER_REGISTRY.md.", file=sys.stderr)
        return 2
    if len(registry_tables) != len(set(registry_tables)):
        duplicates = sorted({table for table in registry_tables if registry_tables.count(table) > 1})
        print(f"ERROR: duplicate registry table IDs: {duplicates}", file=sys.stderr)
        return 1

    by_table_name: dict[str, list[str]] = {}
    for table in registry_tables:
        name = table.split(".", 1)[1].upper()
        by_table_name.setdefault(name, []).append(table)

    edges = [match for block in er_blocks for match in EDGE.finditer(block)]
    nodes = {name for edge in edges for name in (edge.group(1), edge.group(3))}
    unmatched = sorted(name for name in nodes if name not in by_table_name)
    ambiguous = sorted(name for name in nodes if len(by_table_name.get(name, [])) != 1)
    matched_tables = {by_table_name[name][0] for name in nodes if len(by_table_name.get(name, [])) == 1}
    omitted = sorted(set(registry_tables) - matched_tables)

    print(f"ER views: {len(er_blocks)}")
    print(f"ER relationship lines: {len(edges)}")
    print(f"Unique ER entities: {len(nodes)}")
    print(f"Registry tables: {len(registry_tables)}")
    print(f"Diagram entities matched to registry: {len(nodes) - len(unmatched) - len(ambiguous)}/{len(nodes)}")
    print(f"Registry tables intentionally omitted from compact views: {len(omitted)}")
    if unmatched or ambiguous:
        if unmatched:
            print(f"ERROR: diagram entities missing from registry: {unmatched}", file=sys.stderr)
        if ambiguous:
            print(f"ERROR: diagram entities with ambiguous table names: {ambiguous}", file=sys.stderr)
        return 1
    print("PASS: every ER diagram entity maps to exactly one registry table.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
