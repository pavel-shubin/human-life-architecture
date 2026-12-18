# HLA — P-07 SQLite isolated constraint probe

**Version:** 0.1.0  
**Date:** 2026-12-18  
**Status:** Partial engine evidence; ADR-009 and P07-G07 remain Open

## 1. Execution

- Engine: SQLite 3.46.1
- Runtime: Python 3.13.5, stdlib sqlite3
- Database: in-memory, synthetic probe schema only
- Command: `python sqlite_constraint_probe.py`
- Result: **8/8 checks passed; 0 failed**
- Probe source SHA-256: `2b6e84b66e8fdffd8fb79041dd0c874abfcab94ebdad32e6143d03b5c3f845e2`
- Machine result: `p07-db-probes/sqlite-run.json`

## 2. Verified behaviors

| Check | Result |
|---|---|
| Composite deferred FK allows parent to be inserted later in the same transaction | Pass |
| Deferred FK rejects unresolved reference at commit | Pass |
| XOR-style CHECK accepts exactly one subtype | Pass |
| XOR-style CHECK rejects mixed subtype values | Pass |
| Partial unique index rejects duplicate active root | Pass |
| Duplicate primary key raises an integrity error | Pass |
| Explicit rollback leaves no partial row | Pass |
| Foreign-key enforcement pragma is enabled | Pass |

## 3. Limits and disposition

This probe demonstrates selected SQLite engine behaviors only. It is not the HLA physical schema, does not cover all 60 FK constraints or all composite memberships, and does not validate hierarchy cycles, same-revision parent rules, concurrent writer races, merge locking/idempotency, production RLS equivalents, backup/restore, workload, or migration tooling.

No PostgreSQL comparison run was possible in this environment. SQLite remains a candidate only; this evidence does not select it or close ADR-009. PM-AUD-001/003/006 remain open or partially addressed; P07-G07 remains Open. No production DDL or migration was created.
