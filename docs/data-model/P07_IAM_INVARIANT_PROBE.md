# HLA — P-07 IAM accepted-invariant probe

**Version:** 0.1.0  
**Date:** 2026-12-18  
**Status:** Limited executable invariant evidence; ADR-010 remains Open

## 1. Scope

This is a pure-function test probe derived only from already accepted IAM-02 rules in `IAM_ACCESS_CONTROL_MODEL.md 0.3.3`. It does not create a role catalog, capability mapping, identity provider, session implementation, policy DSL or production authorization evaluator.

## 2. Execution

- Runtime: Python 3.13.5
- Command: `python iam_invariant_probe.py`
- Result: **23/23 checks Pass; 0 Fail**
- Source: `p07-iam-probes/iam_invariant_probe.py`
- Machine output: `p07-iam-probes/iam-run.json`
- Source SHA-256: `34ce0ce744c79530d7e76b6a1f28cdff1798352ead5dba59e344362dcd3a4099`

## 3. Covered accepted invariants

- Deny-by-default; Pending and Revoked grants do not authorize.
- Exact target version pinning.
- Inclusive `valid_from`, exclusive `valid_until`, NULL end.
- Deny-overrides-allow.
- Policy assignment does not grant permission by itself.
- Global/module/resource scope matching and fail-closed unknown scope.
- Retired policy denies; Superseded policy can continue constraining existing pinned assignments but cannot receive new assignments.
- Inactive account/session and evaluator failure deny.
- Self-grant and self-approval prohibited.
- Revocation defeats a cached prior allow.

## 4. Limitations

The probe does not cover the complete action × capability × role × resource × scope matrix; role composition; delegation; real owner resolvers; visibility/lifecycle checks; COI conflict pairs; emergency access; session/MFA/provider behavior; policy schema validation; concurrent revocation races; cache integration; audit persistence; or module boundary enforcement.

These checks validate small pure functions, not a runtime authorization boundary. No IAM gate is closed. ADR-010 remains Open; exact permission matrix, provider/session/MFA and executable owner-module enforcement remain outstanding. No schema or DDL changes.
