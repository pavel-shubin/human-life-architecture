# IAM accepted-invariant supplementary boundary probe — corrected run

**Run:** P07-IAM-BOUNDARY-002  
**Status:** PASS — baseline 23/23 and supplementary 12/12  
**Environment:** Python 3.13.5  
**Target:** current committed `p07-iam-probes/iam_invariant_probe.py` pure-function evaluator  
**Evidence class:** test-harness conformance only; not production authorization

## Corrective changes to the isolated evaluator

- Unknown policy states now fail closed rather than being skipped.
- An empty applicable-policy set now denies.
- Expired policies cannot leave a grant authorized by absence of an applicable policy.
- A malformed global policy scope cannot be silently ignored to produce an allow.
- A successful evaluation now requires at least one applicable allow and no applicable deny/unknown effect.

## Rerun results

- Existing accepted IAM-02 baseline: **23/23 Pass, 0 Fail**.
- Supplementary boundary cases: **12/12 Pass, 0 Fail**.
- Combined checks: **35/35 Pass** within the isolated pure-function test harness.

## Evidence boundary

This is not a production authorization service, complete action × capability × role × scope matrix, owner resolver, identity provider/session/MFA implementation, COI/SoD enforcement, emergency-access implementation, persistence, cache invalidation or concurrency evidence. It does not close ADR-010 or PM-AUD-002.

