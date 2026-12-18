# HLA Author Visual Library 1.0 — Acquisition Plan

**Status:** Approved scope; execution in progress  
**Version:** 1.0.0  
**Date:** 2026-12-18  
**Branch:** `docs/author-visual-library-1.0`

## Objective

Deliver a provenance-first, rights-cleared, reproducible collection of authentic historical portraits for the ten authors in the current manifest. This is an editorial asset package, not a change to the canonical data model or production UI.

## Non-negotiable controls

1. No AI-generated, reconstructed, or lookalike portraits.
2. A source URL is not an acquired asset and is not proof of reuse rights.
3. Do not download, mirror, transform, or publish an asset until its rights gate permits the relevant action.
4. Do not buy licences, accept paid terms, or incur costs without explicit owner approval of the exact price and scope.
5. Preserve originals byte-for-byte. Derivatives are separate files and must retain provenance to the original.
6. Keep unapproved assets out of public builds and public repositories.
7. Keep the current initials fallback. No UI/design integration in this package.
8. Do not change the HLA canonical/physical data model, SQL, DDL, or migrations.

## Work packages

| WP | Work | Deliverable | Exit condition |
|---|---|---|---|
| WP-01 | Inventory | Reconciled ten-author register | Every candidate and open issue identified |
| WP-02 | Rights clearance | Requests, replies, licence copies, rights register | Intended uses and territories documented |
| WP-03 | Alternatives | Alternative candidates for blocked/unavailable images | Candidate provenance and rights reviewed |
| WP-04 | Acquisition | Original files and acquisition receipts | Original bytes and local SHA-256 recorded |
| WP-05 | Processing | Reproducible derivatives | Processing profile and output hashes recorded |
| WP-06 | Metadata | Validated manifest and provenance records | Manifest agrees with files and evidence |
| WP-07 | Validation | Automated and visual test reports | All blocking checks pass |
| WP-08 | Integration readiness | Integration contract and handoff | Developer package complete; no UI changes made |
| WP-09 | Acceptance | Final acceptance report | Owner accepts package or explicitly accepts per-author no-image dispositions |

## Per-asset state model

- `research_candidate`: source identified; no acquisition permission implied.
- `rights_review`: evidence is being assessed.
- `permission_requested`: request sent; no permission assumed.
- `blocked`: known restriction or missing required permission.
- `rights_cleared`: documentary basis supports the specified intended use.
- `acquisition_approved`: rights-cleared and owner-approved to acquire.
- `acquired_unverified`: bytes obtained but integrity/source checks incomplete.
- `acquired_verified`: original verified and SHA-256 recorded.
- `processed`: derivatives generated and validated.
- `editorially_approved`: identity, quality, crop, and attribution approved.
- `integration_ready`: all gates passed for the intended HLA release.

Never infer a later state from an earlier one. In particular, `rights_cleared` does not mean `acquired_verified`, and `acquired_verified` does not mean `integration_ready`.

## Acquisition order

1. Resolve the four stronger candidates first: Kant, Darwin, Elias, Geertz.
2. In parallel, request/verify source and territorial evidence for Boas and Vygotsky.
3. Request rights/provenance clarification for Cassirer and Rubinstein; identify alternatives.
4. Find a US-facing alternative for Scheler unless a suitable permission is obtained.
5. Keep Leontiev blocked until the exact licence, scope, fee, and budget are approved.
6. Reconcile all ten authors and record an approved no-image disposition where no suitable asset can be cleared.

## Required acquisition record

For every downloaded original, record: asset ID; author ID; exact source page; exact file URL or archive object identifier; acquisition timestamp (UTC); operator; original filename; MIME type; format; width and height; byte length; SHA-256; source-provided checksum and algorithm if any; licence/permission evidence reference; and any download or conversion notes.

## Release gate

A package may be labelled Ready for Integration only when each author has either:
- one editorially approved primary asset with verified rights, original bytes, derivatives, attribution, and checksums; or
- an owner-accepted no-image disposition that preserves the existing initials fallback.

No unresolved permission, rights, identity, provenance, or integrity issue may be silently waived.
