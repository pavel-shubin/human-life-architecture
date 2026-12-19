# P-07.5 execution checkpoint 003 — GitHub Actions evidence

**Date:** 2026-12-19  
**Repository:** shubinlabs/human-life-architecture  
**Branch:** main  
**Code checkpoint:** f78c2f11b49b426ae146b9bb416aa65147bf4357  
**Read-back checkpoint:** 466bbb28ca2d83a1807a46db3871a4bb78f9b115  
**Workflow:** .github/workflows/evidence.yml  
**Successful run:** https://github.com/shubinlabs/human-life-architecture/actions/runs/50388991634  
**Run number:** 13  
**Conclusion:** success  
**Machine artifact:** hla-p07-evidence-13 (artifact ID 17267243520; downloaded and read back)

## 1. Execution environment

- GitHub-hosted Ubuntu runner.
- Python 3.13.18.
- Mistune 3.2.1; Bleach 4.1.0; PyYAML 6.0.3 (from pinned requirements and run output).
- Dependencies installed from docs/data-model/adr005-harness/requirements.txt.
- Workflow exit status: 0.
- Artifact contains six JSON result files and was independently downloaded and inspected.

## 2. Executed evidence

| Workstream / probe | Result | Scope |
|---|---:|---|
| ADR-005 corpus run 002 | 51 assertions, Pass | Synthetic F-02..F-06; 15/15 A/B/C round-trips |
| Component property probe | 420/420, Pass | Deterministic bounded parser/sanitizer corpus |
| Parser/security probe | 29/29, Pass | Markdown AST, Bleach allowlist and PyYAML SafeLoader checks |
| Serializer-linked ADR-005 | 87/87, Pass | A/B/C round-trip → Mistune renderer → Bleach sanitizer; F-02..F-06; 10 hostile inputs |
| Typed resolver test doubles | 100/100, Pass | 8/31 fields with explicit finite owner-approved policies |
| Resolver policy boundary | 88/88, Pass | Same eight approved policies; negative and cross-field isolation; zero policy expansion |
| IAM supplementary boundary | 12/12, Pass | Supplementary pure-function boundary vectors |
| IAM accepted-invariant baseline | 23/23, Pass | Existing accepted IAM-02 pure-function baseline; combined 35/35 |
| Workload/ACL correctness | 19/19, Pass | Synthetic corpus: 40 entities, 50 relations, 100 documents, 8 users; seed 20261218 |

Machine-readable files in the artifact:
- adr005-harness/run-results.json
- adr005-harness/serializer-linked-run.json
- p07-resolver/typed-resolver-run-002.json
- p07-resolver/resolver-policy-boundary-run-002.json
- p07-iam-probes/iam-boundary-run-002.json
- p07-workload/workload-acl-run-002.json

Component and parser/security probe reports were emitted in the successful workflow log; their existing committed report files remain the repository references.

## 3. Harness corrections required for valid execution

1. The serializer-linked probe originally searched the entire sanitized output string for dangerous URL substrings. This incorrectly failed on inert escaped source text. The assertion now inspects parsed HTML tags and attributes; the successful rerun reports 87/87.
2. The typed resolver script raised SystemExit at module scope, preventing resolver_policy_boundary_probe.py from importing its policy/function definitions and executing its own assertions. The typed resolver's CLI output/exit block is now guarded by __main__; the boundary probe then executed and persisted its JSON output. The successful rerun reports 88/88.

The earlier failed workflow attempts remain historical troubleshooting records. They are not evidence of a product vulnerability or of a passed test. Only run 13 is the accepted execution record for this checkpoint.

## 4. Evidence limits and gate disposition

- All content/resolver/IAM/workload tests are synthetic, bounded or pure-function/test-double evidence.
- Typed resolver coverage remains 8/31 fields; 23 fields remain blocked pending exact owner-approved policy/resolver details.
- No production owner resolver, complete permission matrix, identity/session provider, real runtime authorization, database schema/engine, event transport, workload benchmark, SLO, concurrency/race test, privacy/legal policy or XSS certification was exercised.
- Workload/ACL result is a correctness smoke, not a benchmark or query-plan measurement.
- ADR-005 remains Open; no canonical A/B/C format is selected; F-01 provenance/permission remains unresolved.
- ADR-009, ADR-010, ADR-011, EVT-OPEN-001..008 and LDM-OPEN-011 remain Open/Deferred as applicable.
- P07-G01..G11 remain independently Open; no gate is closed by this checkpoint.
- PM-AUD-002, PM-AUD-008 and PM-AUD-011 may be updated to reflect additional partial evidence, but not promoted to Passed.
- Physical model audit remains NOT PASSED; Stage 3 remains In Progress; physical-model acceptance is not prepared.
- No production SQL, DDL, ORM schema, migrations or provisioning are authorized.

## 5. Next actions

1. Update P07_EVIDENCE_GATE_REGISTER.md with the run 13 results and artifact reference.
2. Update the P-07.5 execution package and cross-document references.
3. Perform a focused evidence delta review for PM-AUD-002, PM-AUD-008 and PM-AUD-011; keep the overall audit NOT PASSED.
4. Continue independent blocked workstreams: PostgreSQL/full-model constraints, actual Mermaid rendering, full IAM matrix/runtime owner enforcement, exact event owner decisions, approved workload baseline and privacy/legal review.
5. Read back all changed documents and then perform the integrated PM-AUD-001..012 re-audit. Do not issue physical-model acceptance unless the audit passes and the owner separately accepts the exact model version.


## Post-checkpoint synchronization — 2026-12-19

Completed the synchronization actions listed above:
1. P07_EVIDENCE_GATE_REGISTER.md 0.6.2 updated with run 13 and partial dispositions for P07-G01, G03, G04 and G09.
2. P07_UNIFIED_EXECUTION_PACKAGE.md updated to 0.1.7.
3. Focused evidence delta review completed: PHYSICAL_MODEL_AUDIT.md 1.11.3 and PHYSICAL_MODEL_REVIEW_REPORT.md 1.2.27. PM-AUD-002/008/011 remain Partially Addressed; overall audit remains NOT PASSED.
4. HANDOFF.md, PROJECT_STATE.md, ROADMAP.md, WORK_LOG.md and CHAT_LOG.md synchronized and read back from the canonical GitHub repository.

The gate register contains P07-G01..G11; all remain independently Open or Deferred as applicable. Remaining work is the continuation of the blocked evidence workstreams and the integrated PM-AUD-001..012 re-audit. No SQL/DDL/migrations or physical-model acceptance.
