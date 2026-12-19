# IAM accepted-invariant supplementary boundary probe

**Run:** P07-IAM-BOUNDARY-001  
**Status:** FAIL — 8/12 pass; 4 fail  
**Environment:** Python 3.13.5  
**Target:** pinned pre-fix snapshot `p07-iam-probes/iam_evaluator_snapshot_pre_fix.py` used by `iam_boundary_probe.py`  
**Evidence class:** test-harness conformance only; not production authorization

## Failures

1. **Unknown policy state fails open:** evaluator ignores an unknown state and returns allow.
2. **No applicable policy fails open:** an active grant with an empty applicable-policy set returns allow.
3. **Expired policy fails open:** filtering an expired policy leaves no applicable policy, but evaluator returns allow.
4. **Malformed global policy scope fails open:** malformed global scope is ignored, leaving no applicable policy, but evaluator returns allow.

These are defects in the isolated evaluator/test double, not evidence of a production authorization bypass. They conflict with the documented fail-closed expectation for unknown policy/evaluator state and the requirement that effective access depend on valid policy context. Do not treat the existing 23/23 probe as sufficient coverage of these boundary conditions.

## Passed checks

Future/expired grant validity, wrong module scope, unknown policy effect, malformed global grant scope, valid global scope match, deny-overrides-allow and unknown request scope behaved as expected.

## Disposition

- Keep ADR-010 and PM-AUD-002 open.
- Correct the evaluator/test double only against the already accepted IAM-02 contract, then rerun baseline 23 checks plus these 12 checks.
- Do not infer role/capability mappings, IdP/session/MFA, COI/SoD or emergency-access policy.
- No production implementation or schema changes are authorized.

