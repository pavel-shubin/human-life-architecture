# P-07 — approved growing-public-platform synthetic profile evidence

**Date:** 2026-12-19  
**Owner decision:** Approved for first synthetic corpus generation and benchmark-harness preparation  
**Scale:** Growing public platform  
**Disposition:** Synthetic data generation and bounded ACL correctness PASS; DB/search performance benchmark remains OPEN

## 1. Approved profile

| Dataset / target | Owner-approved value |
|---|---:|
| Canonical entities | 100,000 |
| Relations | 1,000,000 |
| Content revisions | 250,000 |
| Search documents | 100,000 |
| Synthetic actors | 10,000 |
| Sustained concurrency target | 100 |
| Burst concurrency target | 500 |
| Repeats per cold/warm phase | 5 |

Concurrency, repeats and percentile reporting are approved as the intended later engine-backed test shape. They were not exercised by the corpus/ACL runs below.

## 2. Streaming corpus generation — PASS

- Workflow: [HLA Package 5 approved synthetic growth corpus](https://github.com/shubinlabs/human-life-architecture/actions/runs/50426057069)
- Run ID: 50426057069
- Exact head: `35258d4814940d5d8379fc71ce2ec734a6ea6e06`
- Job: `generate-growth-corpus` — completed/success.
- Runtime: CPython 3.13.18.
- Result: **1,460,000 records** generated and streamed to deterministic JSONL.GZ.
- Counts: 100,000 entities; 1,000,000 relations; 250,000 content revisions; 100,000 search documents; 10,000 actors.
- Logical JSONL SHA-256: `ec74df05b47bf1f2f3b68412dfcfeb32ca857f69ba2786d2247ec3afd7c72461`.
- Compressed corpus: 16,278,224 bytes.
- Determinism self-test: PASS; same-seed sample SHA-256 `f1b3f8e27f91fb4c68681110826e334aeb306b79aeec744ec2f74a6beb6a802c`.
- Artifact: [hla-growing-public-profile-001](https://github.com/shubinlabs/human-life-architecture/actions/runs/50426057069/artifacts/17284425060), 15,440,657-byte ZIP, digest `sha256:f7bff83c77fae84bfca20f5d2feae9e363fc060758d391cca77a0f48686e6f46`.

## 3. ACL correctness run — PASS

- Workflow: [HLA Package 5 approved synthetic growth profile](https://github.com/shubinlabs/human-life-architecture/actions/runs/50426314265)
- Run ID: 50426314265
- Exact head: `86ce3a5afeb058e503b1e1603fe23565a36f48a8`
- Job: `synthetic-growth-profile` — completed/success.
- Runtime: CPython 3.13.18.
- Parameters: 100,000 entities; 1,000,000 relations; 250,000 revisions; 100,000 documents; 10,000 users; seed 20261219.
- Result: **22/22 assertions passed; 0 failed**.
- Corpus SHA-256: `c3288afe4eede9c5160a75350f0d02db7a5b7ff8f6728876722fb1c26e733aec`.
- Public documents returned by the synthetic public predicate: 7,355.
- Artifact: [hla-p07-approved-growth-profile-12](https://github.com/shubinlabs/human-life-architecture/actions/runs/50426314265/artifacts/17284315710), 1,221 bytes, digest `sha256:c66458d65aea015e4dc81b3c9b9a2f70253f8c4c45c6abf9f2b6413f8e94214e`.

The 22 assertions cover deterministic sample generation; revision count/reference/number/locale integrity; public-only Published/current/visible filtering; finite source kinds; fail-closed protected access for absent/false/unknown owner authorization; explicit allow; and negative public-state cases.

## 4. Evidence boundary and remaining work

These results prove reproducible synthetic fixture generation and bounded ACL oracle correctness only.

They do **not** prove:
- database or search-engine performance;
- 100 sustained / 500 burst concurrent request behavior;
- p50/p95/p99 latency, throughput or production capacity;
- EXPLAIN/query plans, index efficiency, cache behavior or resource saturation;
- complete IAM action × resource × scope × subject × state × context correctness;
- production module-owner adapters or live authorization enforcement;
- representative production data distribution, graph skew, search language relevance or read/write mix.

No DB/search engine was selected or exercised. ADR-009/ADR-011 and P07-G04 remain Open. Numeric latency/SLO acceptance thresholds remain unset. P07-G04 is not Passed by this evidence alone.
