#!/usr/bin/env python3
"""Render every fenced Mermaid block in repository Markdown with Mermaid CLI.

The job is a syntax/render smoke check. It does not validate ER semantics,
foreign-key correctness, database constraints, or architecture decisions.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = Path(os.environ.get("MERMAID_OUTPUT_DIR", str(ROOT / "artifacts" / "mermaid-rendered")))
PUPPETEER_CONFIG = ROOT / "scripts" / "mermaid-puppeteer-config.json"
FENCE = re.compile(r"^\x60\x60\x60mermaid[ \t]*\r?\n(.*?)^\x60\x60\x60[ \t]*$", re.MULTILINE | re.DOTALL)
SKIP_PARTS = {".git", "node_modules", "artifacts"}


def main() -> int:
    renderer = shutil.which("mmdc")
    if not renderer:
        print("ERROR: Mermaid CLI executable 'mmdc' is not installed.", file=sys.stderr)
        return 2

    OUTPUT.mkdir(parents=True, exist_ok=True)
    total = 0
    failures: list[str] = []

    for markdown in sorted(ROOT.rglob("*.md")):
        if any(part in SKIP_PARTS for part in markdown.relative_to(ROOT).parts):
            continue
        content = markdown.read_text(encoding="utf-8")
        blocks = FENCE.findall(content)
        for index, source in enumerate(blocks, start=1):
            total += 1
            relative = markdown.relative_to(ROOT).with_suffix("")
            stem = "__".join(relative.parts) + f"__diagram_{index:02d}"
            input_file = OUTPUT / f"{stem}.mmd"
            output_file = OUTPUT / f"{stem}.svg"
            input_file.write_text(source.strip() + "\n", encoding="utf-8")
            result = subprocess.run(
                [renderer, "-p", str(PUPPETEER_CONFIG), "-i", str(input_file), "-o", str(output_file)],
                text=True,
                capture_output=True,
                check=False,
            )
            if result.returncode != 0:
                failures.append(f"{markdown.relative_to(ROOT)} block {index}: {result.stderr.strip() or result.stdout.strip()}")
                print(f"FAIL {markdown.relative_to(ROOT)} block {index}")
            else:
                print(f"PASS {markdown.relative_to(ROOT)} block {index} -> {output_file.name}")

    if total == 0:
        print("ERROR: no fenced Mermaid blocks found.", file=sys.stderr)
        return 2
    if failures:
        print(f"\n{len(failures)} of {total} Mermaid blocks failed to render:", file=sys.stderr)
        for failure in failures:
            print(f"- {failure}", file=sys.stderr)
        return 1

    print(f"\nRendered {total} Mermaid blocks successfully.")
    print(f"SVG artifacts: {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
