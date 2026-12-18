# HLA — Package 5 exhaustive ACL Cartesian follow-up

**Run:** HLA-PKG05-ACL-CARTESIAN-001  
**Version:** 0.1.0  
**Status:** PASS — 821/821 synthetic correctness assertions  
**Branch:** `stage-03/pkg05-acl-cartesian-followup-001`  
**Exact tested commit:** `ebf5669e75081632d8796101e5220933d0f79d77`

## Execution

- GitHub Actions run: [50407755614](https://github.com/shubinlabs/human-life-architecture/actions/runs/50407755614) — SUCCESS.
- Mermaid validation run: `50407755526` (separate repository documentation check; result tracked independently).
- Environment: GitHub-hosted Ubuntu 26.04.1 LTS; CPython 3.13.18.
- Command: `python docs/data-model/p07-workload/package05_acl_cartesian_probe.py`.
- Machine artifact: [hla-package-05-cartesian-1](https://github.com/shubinlabs/human-life-architecture/actions/runs/50407755614/artifacts/17276450399), artifact SHA-256 `69e39d7633d63feeadcd7306fa2a3f093c83d7b1279d1e8955f6c35df9f289a5`.

## Results

| Check family | Cases | Passed |
|---|---:|---:|
| Public ACL Cartesian product | 800 | 800 |
| Protected owner-boundary matrix | 16 | 16 |
| Revocation/staleness sequence | 5 | 5 |
| **Total** | **821** | **821** |

The public matrix spans 8 source values (five approved kinds plus admin audit, unknown and null), 5 publication states, 5 visibility states and 4 current/stale/unknown values. Exactly 5 combinations are expected to allow. Protected requests require both an explicit owner-boundary allow and a current source. Revocation/staleness cases deny when the owner denies or the source is stale.

## Evidence boundary

- This is a synthetic predicate/correctness matrix, not a real IAM adapter, owner resolver, role/capability matrix or authorization audit.
- No database or search engine, query plan, throughput, latency, p50/p95/p99 or representative workload baseline was tested.
- The owner-boundary boolean remains a test input, not an approved IAM policy.
- ADR-010 remains Open; ADR-011 remains Open; P07-G04 and PM-AUD-008 remain Open/Partially Addressed.
- No P-07 gate is closed. No production DDL, schema, migration or provisioning is authorized.
