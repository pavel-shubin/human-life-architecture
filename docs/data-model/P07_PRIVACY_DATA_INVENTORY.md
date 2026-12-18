# HLA — P-07 privacy/legal data inventory for LDM-OPEN-011

**Version:** 0.1.0  
**Date:** 2026-12-18  
**Status:** Preliminary technical inventory — not a privacy policy, legal opinion or owner-approved retention schedule  
**Related gate:** LDM-OPEN-011 / PM-AUD-010 / EVT-OPEN-007

## 1. Purpose and constraints

This inventory identifies where personal, confidential or sensitive information may occur in the current HLA candidate model so that the owner and qualified counsel can determine jurisdiction-specific obligations and policy. It does not determine lawful basis, retention periods, consent, erasure exceptions, controller/processor roles or legal holds.

No retention period, legal basis, jurisdiction, user-rights workflow or erasure exception is invented here. LDM-OPEN-011 remains Deferred until evidence and explicit owner approval exist.

## 2. Candidate data inventory

| Data domain / owner | Candidate records and fields | Potential data classes | Privacy/legal questions requiring decision |
|---|---|---|---|
| Identity & Access | user_account, external_identity, credential_reference, user_session, access_grant, policy_assignment; stable user/actor IDs, issuer/subject, session fingerprints, validity and revocation facts | Personal; Restricted Secret references; Internal | Account identity scope, pseudonymous IDs, session/security-log retention, credential proof, account closure, access/export rights, breach evidence |
| Editorial Workflow | submission, editorial_assignment, review, editorial_decision, appeal, COI declarations, author attribution and reviewer comments | Personal; Editorial Confidential; Public after explicit publication | Author/reviewer confidentiality model, peer-review anonymity, COI data access, appeal history, publication notices, retraction and correction obligations |
| Content Management | content items/revisions, authorship markers, comments/annotations where modeled, media metadata, source originals, render projections | Public; Personal; Editorial Confidential; Restricted depending on content | Personal data embedded in long-form text, author consent/attribution, third-party source rights, metadata/EXIF, publication/removal and derived-render cleanup |
| Knowledge Core | canonical entities, aliases, external identifiers, duplicate/merge/retirement history, provenance | Public; Internal; Personal if entity describes an identifiable person | Public-person records vs private account data, correction/merge rights, alias history visibility, provenance disclosure, non-erasure duties |
| Scientific Apparatus / Graph | sources, citations, evidence, assessments, argument rationale, relation provenance | Public; Internal; Personal if submitted evidence or source material identifies people | Research integrity and provenance preservation vs privacy rights; redaction/correction without falsifying historical evidence |
| Import & Data Quality | raw archive, manifests, staging records, validation errors, previews, reconciliation/report artifacts | Unknown until inspected; may include Personal, Editorial Confidential or Restricted | Quarantine access, minimization, malware/sensitive-data scan, source rights, failed-import disposal, retry/reconciliation and audit evidence |
| Search & Discovery | indexed content/entity fields, snippets, facets, ACL/visibility metadata, indexing jobs | Inherits source classification; may amplify exposure | Deindex timing, stale cache/index failure, search-log retention, query privacy, rebuild and erasure propagation |
| Learning | learning paths, steps, learner progress, progress events | Personal; Internal | Learner profile, progress privacy, access/export, retention, deletion and aggregation/anonymization |
| AI Assistance | prompt/context snapshots, tool invocations, provider responses, suggestions, review outcomes, provenance | May inherit Personal, Editorial Confidential or Restricted from retrieved context | Data minimization, provider/region, transfer mechanism, training/retention terms, user notice/consent where required, prompt/output retention, tool logs, deletion and human review |
| Public Experience | public projections, routes, sitemap, cached pages | Public only if visibility check passes; accidental Personal/Confidential exposure risk | Publication eligibility, cache invalidation, emergency unpublish, search-engine caches and downstream copies |
| Administration & Audit | audit_event, governance requests, access reviews, administrative settings, actor/subject/resource refs and reason text | Internal; Personal; Editorial Confidential; Restricted | Audit integrity vs data minimization, reason-text minimization, access restrictions, audit retention, legal holds and subject access |
| Infrastructure & Operations | backups, restore copies, logs, metrics, traces, crash dumps, temporary files and secret-manager metadata | Inherits source classification; may contain Personal/Restricted if uncontrolled | Backup retention, geographic location, encryption, operator access, log redaction, deletion propagation, restore and re-delete obligations |

## 3. Cross-cutting processing locations to inventory

- Primary relational store and transaction history.
- Canonical content files and non-Markdown source originals.
- Object/file storage for media and import archives.
- Search index and graph/public projections.
- Outbox/inbox payloads, poison-message storage and replay archives.
- Application logs, audit events, observability traces and crash dumps.
- AI provider request/response paths and tool-result references.
- Backups, snapshots, replicas, exports and disaster-recovery copies.
- Local developer/test fixtures and support bundles.

Every location must be mapped to an owner, purpose, access boundary, data class, lifecycle and deletion/reconciliation path before production use.

## 4. Decisions and evidence still missing

1. Applicable jurisdictions and target-user/geographic scope; controller, joint-controller and processor roles.
2. Processing purposes and lawful basis for each data category and operation.
3. Data-subject categories, including whether minors or vulnerable groups are in scope.
4. User rights and request verification: access, correction, portability, objection, restriction and erasure where applicable.
5. Retention triggers and schedules for accounts, sessions, editorial/review records, submissions, imports, AI context, progress, audit, logs, backups and derived indexes.
6. Exceptions for scientific/research integrity, publication history, legal claims, fraud/security evidence, public-interest records and legal holds.
7. Whether pseudonymization/anonymization is sufficient for any retained records, including re-identification risk.
8. Third-party source, author, reviewer, media and licensing obligations.
9. AI provider locations, transfer mechanisms, retention/training settings, subprocessors and deletion attestations.
10. Backup restore behavior: how deletion/rectification requests are reapplied after restoring an older snapshot.
11. Search/index/cache propagation and proof that stale copies are no longer served.
12. Audit-event minimization and retention without weakening tamper-evidence or security obligations.
13. Owner approval, legal review evidence, policy versioning and accountable decision owners.

## 5. Safe technical work possible before legal policy

- Keep external AI transmission disabled by default and maintain allowlist/human approval.
- Minimize event/audit/transition payloads; do not copy secrets or unrestricted personal data.
- Keep import material quarantined and deny access by default until inspection/validation.
- Preserve owner boundaries and current authorization/visibility checks.
- Avoid introducing new personal-data fields or new storage locations.
- Keep retention/erasure implementation disabled where policy is undefined; do not invent automatic deletion rules.
- Prepare data-location and access inventories without claiming legal compliance.

## 6. Disposition

LDM-OPEN-011 remains **Deferred / Open**. This inventory is a preparation artifact only. It does not satisfy legal review, does not establish a lawful basis, does not approve a retention schedule, and does not authorize data erasure or legal-hold behavior. PM-AUD-010 remains Deferred; Stage 3 remains In Progress; no SQL/DDL/migrations.
