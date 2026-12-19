#!/usr/bin/env python3
"""Stream the owner-approved HLA synthetic growth profile to deterministic JSONL.GZ.

This creates synthetic benchmark data only. It does not connect to a database/search
engine, send requests, or measure performance.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import random
import sys
from collections import Counter
from pathlib import Path
from typing import Iterator

PROFILE = {
    "entities": 100_000,
    "relations": 1_000_000,
    "content_revisions": 250_000,
    "search_documents": 100_000,
    "actors": 10_000,
    "sustained_concurrency_target": 100,
    "burst_concurrency_target": 500,
    "repeats_per_phase": 5,
}
NODE_TYPES = tuple(f"K-{i:02d}" for i in range(1, 10))
LIFECYCLES = ("Active", "Retired", "Merged")
RELATION_TYPES = tuple(f"REL-{i:03d}" for i in range(1, 31))
SOURCE_KINDS = ("knowledge_entity", "content_revision", "relation")
PUBLICATION_STATES = ("Published", "Draft", "Retracted")
VISIBILITIES = ("Public", "Private", "Restricted")
LOCALES = ("en", "ru", "de")


def records(seed: int, profile: dict[str, int]) -> Iterator[dict]:
    rng = random.Random(seed)
    for i in range(profile["entities"]):
        yield {"dataset": "entities", "id": f"ent-{i:06d}",
               "node_type": rng.choice(NODE_TYPES), "lifecycle": rng.choice(LIFECYCLES)}
    for i in range(profile["relations"]):
        yield {"dataset": "relations", "id": f"rel-{i:07d}",
               "source_ref": f"ent-{rng.randrange(profile['entities']):06d}",
               "target_ref": f"ent-{rng.randrange(profile['entities']):06d}",
               "relation_type": rng.choice(RELATION_TYPES),
               "state": rng.choice(("Active", "Retired"))}
    for i in range(profile["content_revisions"]):
        yield {"dataset": "content_revisions", "id": f"rev-{i:06d}",
               "content_id": f"content-{i // 2:06d}", "revision_no": i % 2 + 1,
               "locale": rng.choice(LOCALES)}
    for i in range(profile["search_documents"]):
        kind = SOURCE_KINDS[i % len(SOURCE_KINDS)]
        limits = {"knowledge_entity": profile["entities"],
                  "content_revision": profile["content_revisions"],
                  "relation": profile["relations"]}
        prefix = {"knowledge_entity": "ent", "content_revision": "rev", "relation": "rel"}[kind]
        width = 7 if prefix == "rel" else 6
        yield {"dataset": "search_documents", "id": f"doc-{i:06d}",
               "source_kind": kind, "source_ref": f"{prefix}-{rng.randrange(limits[kind]):0{width}d}",
               "publication_state": rng.choice(PUBLICATION_STATES),
               "visibility": rng.choice(VISIBILITIES), "is_current": rng.choice((True, True, False)),
               "locale": rng.choice(LOCALES)}
    for i in range(profile["actors"]):
        yield {"dataset": "actors", "id": f"actor-{i:05d}", "synthetic": True}


def write_corpus(seed: int, output: Path) -> dict:
    digest = hashlib.sha256()
    counts: Counter[str] = Counter()
    distributions: dict[str, Counter[str]] = {
        "node_type": Counter(), "lifecycle": Counter(), "relation_type": Counter(),
        "publication_state": Counter(), "visibility": Counter(), "locale": Counter()
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, compresslevel=6, mtime=0) as compressed:
            for record in records(seed, PROFILE):
                line = (json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n").encode()
                digest.update(line)
                compressed.write(line)
                counts[record["dataset"]] += 1
                for key in distributions:
                    if key in record:
                        distributions[key][str(record[key])] += 1
    expected = {key: PROFILE[key] for key in ("entities", "relations", "content_revisions", "search_documents", "actors")}
    actual = {
        "entities": counts["entities"], "relations": counts["relations"],
        "content_revisions": counts["content_revisions"],
        "search_documents": counts["search_documents"], "actors": counts["actors"]
    }
    if actual != expected:
        raise RuntimeError(f"record count mismatch: expected={expected}, actual={actual}")
    return {
        "run": "P07-SYNTHETIC-GROWTH-CORPUS-001", "status": "PASS",
        "profile": PROFILE, "seed": seed, "python": sys.version.split()[0],
        "records_total": sum(actual.values()), "counts": actual,
        "logical_jsonl_sha256": digest.hexdigest(),
        "compressed_corpus_bytes": output.stat().st_size,
        "corpus_file": output.name,
        "distributions": {k: dict(sorted(v.items())) for k, v in distributions.items()},
        "limitations": [
            "Synthetic data generation only; no DB/search engine was selected or exercised.",
            "No concurrent request, latency, throughput, EXPLAIN or SLO benchmark was run.",
            "No real personal data, IAM roles, capabilities or production owner adapters are represented."
        ]
    }


def self_test() -> dict:
    # Small deterministic fixture exercises stable generation without duplicating the full corpus.
    mini = {"entities": 20, "relations": 40, "content_revisions": 15,
            "search_documents": 30, "actors": 8}
    def sample(seed: int) -> str:
        h = hashlib.sha256()
        for row in records(seed, mini):
            h.update((json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n").encode())
        return h.hexdigest()
    first, second = sample(20261219), sample(20261219)
    if first != second:
        raise RuntimeError("deterministic self-test failed")
    return {"status": "PASS", "same_seed_same_fixture_sha256": first}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=20261219)
    parser.add_argument("--output-dir", type=Path, default=Path("artifacts"))
    args = parser.parse_args()
    test = self_test()
    corpus_path = args.output_dir / "hla-growing-public-profile-001.jsonl.gz"
    result = write_corpus(args.seed, corpus_path)
    result["determinism_self_test"] = test
    manifest = args.output_dir / "hla-growing-public-profile-001.manifest.json"
    manifest.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
