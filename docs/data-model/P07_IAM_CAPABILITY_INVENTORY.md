# AZH — P-07 IAM capability inventory and permission-matrix gap analysis

**Version:** 0.1.3  
**Date:** 2026-12-18  
**Status:** Inventory only — no final role/capability mapping, IdP or runtime authorization implementation  
**Related gate:** ADR-010 / P07-G03 / PM-AUD-002

## 1. Authoritative inputs

- ADR-010 in docs/architecture/ADR/README.md: accepted deny-by-default and separation-of-duties principles; exact permissions matrix, identity provider, session/MFA implementation remain Open.
- MODULE_CONTRACTS.md 1.0.6: 12 module owners and their logical commands/queries.
- WORKFLOWS.md 1.0.5: editorial, appeal/COI, import, search, AI and publication authorization boundaries.
- PHYSICAL_LIFECYCLE_STATE_MACHINES.md 0.10.8 §2.3: candidate capability-key families; the document explicitly says they are not a final permission matrix.
- IAM_ACCESS_CONTROL_MODEL.md 0.3.3: IAM-02-OPEN-01..06 accepted; exact action-to-capability-to-role/scope mapping remains open.
- IAM_CREDENTIAL_ROTATION_MODEL.md 0.2.0: IAM-03-OPEN-01..05 accepted; provider/session/MFA choices remain outside its scope.

## 2. Candidate capability families already present in the lifecycle specification

The following are transcribed as candidate families, not accepted permission codes:

| Owning module | Candidate capability family | Related logical commands | Known boundary |
|---|---|---|---|
| Identity & Access | iam.account.manage; iam.credential.manage; iam.grant.manage; iam.policy.manage; iam.session.revoke | authenticate, revokeSession, authorize, grantPermission, revokePermission, createPolicyVersion, activatePolicyVersion, assignPolicy, revokePolicyAssignment, resolveEffectivePermissions | IAM owns grants/policies/sessions; self-grant and self-approval prohibited; exact target versions and scope required |
| Knowledge Core | knowledge.entity.create / edit / merge / retire / resolve | registerEntity, resolveEntity, findDuplicateCandidates, mergeEntities, retireEntity, getEntityHistory | Canonical identity and owner-local lifecycle; merge/retire require owner-specific guards/receipts |
| Content Management | content.item.create / edit / freeze / rights.review | createContent, reviseContent, getRevision, freezeRevision, renderProjection | publishRevision only through explicitly authorized Editorial command; immutable frozen revisions |
| Scientific Apparatus | science.record.create / edit / assess / supersede / method.manage | registerClaimProfile, attachArgument, attachEvidence, registerSource, addCitation, assessEvidence, getProvenance | No second canonical identity; assessment authority and evidence scope require domain owner |
| Graph & Relations | graph.relation.create / edit / retire / taxonomy.manage | createRelation, reviseRelation, validateRelation, retireRelation, queryGraph, rebuildGraphProjection, administerRelationTypes | Taxonomy ownership remains Graph & Relations; delegated governance does not transfer storage ownership |
| Editorial Workflow | editorial.submit / triage / assign / review / decide / publish / emergency_unpublish / appeal.review | submit, triage, assignReviewer, recordReview, requestChanges, approve, reject, schedule, publish, unpublish, correct, retract | Reviewer cannot decide/publish outside assignment; COI checks; emergency unpublish is privileged and post-reviewed |
| Import & Data Quality | ingest.archive.receive / inspect / validate / stage / approve_apply / reconcile / cancel | receiveArchive, inspectArchive, validate, stage, preview, approveApply, reconcile, retry, report | Explicit approval before apply; after Applying, stop/reconcile, no implicit cross-module write or publication |
| Search & Discovery | search.config.manage / index.run / index.retry | indexVersion, deindex, query, facets, rebuildIndex, getIndexHealth | Index is derived; every result must respect current ACL/visibility; public and protected query paths differ |
| Learning | learning.path.create / edit / publish / progress.record | createPath, orderSteps, publishPath, recordProgress, getProgress, resolveLinkedContent | Progress is user-scoped/private by default; only authorized publication gate can publish path |
| AI Assistance | ai.scenario.manage / job.run / suggestion.decide / tool.invoke | requestSuggestion, retrieveAllowedContext, validateOutput, acceptSuggestion, rejectSuggestion, auditAIJob | No direct DB/filesystem; tool scopes are allowlisted; no autonomous merge/publication; human approval for writes |
| Public Experience | public.projection.build / route.manage | getPublicPage, getPublicEntity, browseGraph, searchPublic, getSitemap | Read-only public projection; no draft/review access; visibility must fail closed |
| Administration & Audit | admin.governance.request / review / settings.manage / audit.read | appendAuditEvent, queryAudit, manageAllowedSettings, requestTaxonomyAdministration, reviewAccess | Cannot bypass domain invariants, write domain taxonomies directly or grant implied scientific/editorial authority |

## 3. Already accepted authorization invariants

- Deny by default; server-side check at every protected owner-module boundary.
- Effective access depends on actor/session/account, exact grant target version, role composition, exact policy version, action, resource, lifecycle, scope, validity, visibility and applicable mandatory constraints.
- Deny overrides allow; policy priority cannot override deny.
- Scope kinds are exactly global, module and resource. Organization/group/tenant scope remains excluded.
- valid_from is inclusive; valid_until is exclusive; expiry and revocation are synchronous at the authorization boundary.
- Workflow approval never creates an IAM grant or policy assignment implicitly.
- Technical administration does not imply scientific/editorial authority.
- Self-grant, self-escalation and self-approval are prohibited; SoD/COI applies to sensitive operations.
- Emergency access is distinct, time-bounded, step-up authenticated, reasoned, audited and post-reviewed.
- Unknown scope/ref/policy/evaluator state fails closed; cached permissions cannot override current authorization.

## 4. Missing cells required for ADR-010 closure

The current documents do not provide a complete, owner-approved mapping for:

1. Every protected command/query → exact stable capability key (candidate strings above are not yet normative).
2. Capability → eligible role/permission code and exact catalog version.
3. Principal/subject kinds and identity assurance requirements for each action.
4. Global/module/resource scope assignment and exact resource resolver for each capability.
5. Read vs write vs privileged/irreversible action classification.
6. State-dependent permissions and allowed transition-specific action.
7. Explicit deny policies, conflict resolution and policy-composition behavior beyond accepted deny-overrides-allow.
8. Delegation, grantor authority, grant depth, approval chains and recertification.
9. SoD/COI conflict pairs, reviewer confidentiality modes and authorized exceptions.
10. Emergency capability issuance, step-up/MFA, expiry, monitoring and post-use review.
11. Anonymous/public read path and cache/index authorization boundaries.
12. Service identity lifecycle and machine-to-machine principals; service_principal remains excluded until an IAM-owned registry exists.
13. Identity provider, MFA, recovery, session binding, session expiry/revocation and credential-kind proof.
14. Per-command negative test cases, audit evidence and owner-module enforcement contract.

## 5. Required next work

- Derive the protected command inventory from the 12 module contracts and workflows without inventing new commands.
- For each command, mark Public/Authenticated/Protected and whether it is state-changing or privileged; cite the source contract.
- Propose a matrix row with capability key, role/permission candidate, scope kind, state guard, SoD/COI guard, emergency rule and denial reason. Unknown cells remain explicitly Open.
- Present only genuinely new policy choices to the owner for approval; do not treat P-07 approval as permission to fill missing roles or capability semantics.
- Implement an isolated authorization evaluator/contract harness only after the matrix's owner-approved baseline exists; test deny/allow, expiry/revocation, stale cache, wrong owner, visibility, COI, emergency and replay.
- Keep ADR-010 Open until policy decisions and executable evidence are both sufficient.

## 6. Current disposition

- Existing owner-approved IAM-02 and IAM-03 decisions: Accepted at design level.
- Candidate capability family inventory: extracted from existing lifecycle specification.
- Complete action × capability × role × scope matrix: Not yet produced.
- Identity provider/session/MFA selection: Open.
- Runtime authorization/resolver tests: Not executed.
- PM-AUD-002: Partially Addressed; ADR-010 remains Open.
- No schema additions, SQL, DDL or migrations.


## 6. P-07.4 resolver evidence preparation — 2026-12-18

`P07_TYPED_REFERENCE_RESOLVER_TEST_PLAN.md` 0.1.0 maps the 31/31 field-specific typed-reference registry rows into a common owner-adapter contract and 20 positive/negative conformance vectors. This is test design only: no owner resolver or complete authorization boundary was executed. Exact action-to-capability-to-role/scope mapping, COI/SoD policy matrix, emergency-access implementation, IdP/session/MFA and runtime enforcement remain open under ADR-010. Existing accepted IAM-02 invariants remain binding; no new permission codes or identity-provider decisions are inferred.


## P-07.5 WS-3 supplementary IAM boundary probe — 2026-12-18

- Added `p07-iam-probes/iam_boundary_probe.py`, `iam-boundary-run.json` and `P07_IAM_BOUNDARY_PROBE.md`.
- Re-executed supplementary boundary vectors against the existing isolated pure-function evaluator: **8/12 Pass, 4 Fail**.
- Fail-open defects found in the test double: unknown policy state ignored; empty applicable-policy set allows; expired policy filtered out but still allows; malformed global policy scope ignored but still allows.
- These are defects in the isolated evaluator/test double, not evidence of a production authorization bypass. They expose insufficient coverage in the earlier 23/23 probe and must be corrected against accepted IAM-02 fail-closed rules before rerun.
- ADR-010 and PM-AUD-002 remain Open/Partially Addressed. No role/capability mapping, IdP/session/MFA, COI/SoD or emergency-access policy inferred. No production implementation or schema change.


## P-07.5 WS-3 corrected IAM boundary run 002 — 2026-12-18

- Corrected the isolated IAM-02 evaluator/test double to fail closed on unknown policy state, absence of an applicable policy, expired policy context and malformed global policy scope. The change implements already accepted fail-closed principles; it does not add a permission matrix or new policy.
- Re-ran the original accepted-invariant suite: **23/23 Pass**.
- Re-ran supplementary boundary suite: **12/12 Pass**.
- Combined pure-function harness result: **35/35 Pass**. Artifacts: `p07-iam-probes/iam_boundary_probe_run002.py`, `iam-boundary-run-002.json`, `P07_IAM_BOUNDARY_PROBE_002.md`.
- The initial 8/12 failing run remains preserved as historical evidence. The correction applies only to the isolated test double, not production authorization.
- ADR-010 remains Open: complete action × capability × role × scope matrix, IdP/session/MFA, COI/SoD, emergency access, owner resolver integration, persistence, cache invalidation and runtime/concurrency evidence remain outstanding. PM-AUD-002 remains Partially Addressed.
