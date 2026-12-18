# HLA Author Visual Library 1.0 — Acquisition Plan

**Status:** Free-reuse candidate research complete for current pass; controlled binary intake pending network-enabled execution.  
**Version:** 1.0.1  
**Date:** 2026-12-19  
**Branch:** `docs/author-visual-library-1.0`

## Objective

Deliver a provenance-first package of authentic historical portraits for ten HLA authors. The owner-approved rights rule is strict: use only assets any third party may reuse without individual permission, correspondence, or payment.

## Accepted rights

- CC0 1.0.
- Standard Creative Commons licences that allow commercial reuse and derivatives, including CC BY 4.0 and CC BY-SA 4.0, with required attribution/share-alike obligations.
- Public Domain / PDM only when the source record supports sufficiently clear worldwide reuse.

Exclude NC, ND, research-only/educational-only restrictions, paid licences, individual-permission requirements, ambiguous rights, territorial-only PD, and identity mismatches. If no suitable image is found, preserve the initials fallback.

## Current work packages

| WP | Work | Deliverable | Exit condition |
|---|---|---|---|
| WP-01 | Inventory and research | Ten-author source register | Every candidate disposition documented |
| WP-02 | Rights screening | Free-reuse-only rights register | Only accepted licences/PD candidates proceed |
| WP-03 | Alternatives | Additional open-licence candidates | No paid or permission-required options |
| WP-04 | Acquisition | Original files and receipts | Local SHA-256 and source metadata recorded |
| WP-05 | Processing | Reproducible WebP/JPEG derivatives | Parameters, tool versions and output hashes recorded |
| WP-06 | Metadata | Validated manifest and provenance | Manifest agrees with actual files |
| WP-07 | Validation | Technical and visual reports | All blocking checks pass |
| WP-08 | Integration readiness | Manifest and integration contract | Approved assets plus no-image decisions |
| WP-09 | Acceptance | Final acceptance report | Owner accepts package |

## Current rights-cleared intake candidates

- Kant: Rijksmuseum CC0 1.0 engraving, RP-P-1886-A-10329.
- Darwin: Maull & Fox c.1854 photograph, Public Domain / PDM 1.0.
- Scheler: Rudolf Großmann 1925 drawing, CC BY 4.0.
- Elias: Rob Bogaerts / Anefo 1987 photograph, CC0 1.0.
- Geertz: IAS archive 1992 photograph by Randall Hagadorn, CC BY 4.0; direct binary endpoint still needs to be resolved from the archive's IIIF/download interface.

No candidate becomes an accepted primary until its original binary is acquired, locally hashed, visually checked and recorded. Rights clearance alone does not mean the asset is acquired or integration-ready.

## Authors without a qualifying image in this research pass

- Boas: existing candidates have territorial-only PD evidence.
- Vygotsky: underlying photograph rights chain and territory are not sufficiently clear.
- Cassirer: provenance/rights remain unclear or permission-dependent.
- Leontiev: found candidate is paid and excluded.
- Rubinstein: archival/reproduced images have no qualifying open licence evidence.

Continue searching only for CC0, CC BY, CC BY-SA or clear worldwide Public Domain. Do not send permission requests or buy licences. If no qualifying source is found after reasonable search, record an owner-accepted no-image disposition and retain initials.

## Acquisition record

For each file record asset ID, author ID, exact source page, original URL, UTC retrieval timestamp, operator, filename, MIME, format, dimensions, byte length, source checksum and algorithm (if supplied), local SHA-256, rights evidence, licence and attribution. Preserve original bytes unchanged.

## Network execution

The current container cannot download external binaries (HTTPS request failed). Run the controlled CLI from a network-enabled runner or operator workstation after checking out this branch. Do not upload external image binaries to the public repository unless redistribution is permitted by the licence and repository visibility is acceptable. Keep original files in controlled storage; public-safe derivatives may be committed only after licence and repository checks.
