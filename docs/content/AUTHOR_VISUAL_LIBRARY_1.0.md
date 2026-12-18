# HLA Author Visual Library 1.0

**Status:** Draft — research and metadata baseline  
**Version:** 1.0.0-draft.1  
**Date:** 2026-12-18  
**Scope:** Ten authors associated with the research basis for article 1.2, *Человек в системе научного и философского знания*.

## 1. Purpose

Create a provenance-first collection of authentic portraits for HLA author profiles, article references, and the future “Люди и идеи” gallery.

Permitted image types are divided into two explicit classes: (1) authentic historical photographs, paintings, drawings, and engravings, subject to identity and rights verification; and (2) clearly labelled AI reconstructions, which are original synthetic editorial illustrations and must never be represented as historical photographs, archival objects, or documentary evidence. An AI reconstruction may depict a named author only as an interpretive visualisation; its generation provenance and disclosure are mandatory.

This document is a content/asset register for the prototype and editorial workflow. It does not create or approve database tables, migrations, or a production data model.

## 2. Current implementation baseline

The GitLab repository contains prototype v0.6.1. The author popover already renders author metadata and currently displays initials in the portrait area. The author records are held in `prototype/v0.6.1/src/data/content.js`; the behavior is implemented in `prototype/v0.6.1/src/ui/author-popover.js`.

The current project state records Stage 3 (data model) as In Progress and production implementation as not started. Therefore this package is deliberately limited to editorial documentation and a prototype content manifest. The owner has subsequently authorised a bounded prototype UI integration for approved portraits and the AI reconstruction disclosure. This does not modify the canonical domain model, physical model, or database.

## 3. Asset acceptance rules

1. Authentic historical assets and AI reconstructions are separate asset classes. AI reconstructions are allowed only when explicitly typed and labelled; they are never authentic historical evidence.
2. Verify that the image actually depicts the intended author.
3. Record the creator/photographer or explicitly record “unknown”; never infer authorship.
4. Record the image date or a justified approximate date, source institution/archive, canonical source page, and exact reuse license/rights statement.
5. Record jurisdictional limits. “Public domain” in one jurisdiction is not assumed to mean public domain worldwide.
6. Preserve the downloaded source file unchanged. Derivatives (crop, resize, WebP/JPEG conversion) are separate files and must retain a link to the original asset.
7. Do not download, mirror, or publish a third-party image where the rights statement is unclear or a required licence has not been obtained. AI reconstructions are original generated assets and use the dedicated AI provenance record, not a fabricated archive licence.
8. Do not mark a candidate as the approved primary portrait until editorial and rights review is complete.
9. Credit the photographer/artist and institution exactly as required by the licence; link to the licence and indicate modifications where required.
10. Re-check source availability and licence terms before public release.

## 4. Candidate register

| Author ID | Author | Candidate and provenance | Rights / licence | Status |
|---|---|---|---|---|
| `kant` | Иммануил Кант | Painted portrait c.1790; anonymous, possibly Elisabeth von Stägemann / Anton Graff school; NDLA source; original 1,617 × 1,802 | Commons states PD in source country and US; faithful reproduction of a 2D PD artwork | Candidate; source and original URL verified; final territorial review at intake |
| `darwin` | Чарльз Дарвин | Photograph c.1854; Henry Maull and John Fox (Maull & Fox); UCL Digital Collection item 18869; original 2,448 × 3,456 | Commons states PD in source country and US; PDM 1.0 | Candidate; source and original URL verified |
| `scheler` | Макс Шелер | Anonymous drawing/portrait in *De katholieke encyclopaedie* (1933–1939); original 476 × 581 | Commons states EU anonymous-work term only; no US PD evidence | Blocked for US-facing publication pending separate rights clearance |
| `boas` | Франц Боас | Photograph c.1915; Canadian Museum of History collection item 79-796; original 442 × 554 | Commons states PD in source country and US; verify museum source record and photographer/rights basis | Candidate; source institution identified, rights review open |
| `vygotsky` | Лев Выготский | Portrait dated 1923; reproduced in Vygodskaya & Lifanova (1996); original 1,581 × 2,137 | Commons marks PD/PDM and includes US PD tag; verify original photographer/publication chain | Better-resolution candidate found; territorial/provenance review open |
| `cassirer` | Эрнст Кассирер | Photograph c.1935; CARP credited by Commons; original 310 × 499 | Commons marks PD/PDM and US PD, but CARP's source statement is conditional (CARP property, PD, or permission); specific basis unclear | Blocked pending CARP rights/provenance confirmation; low resolution |
| `elias` | Норберт Элиас | Photograph 22 June 1987; Rob Bogaerts/Anefo; Nationaal Archief inventory 2.24.01.05, item 934-0168; original 1,364 × 1,929 | CC0 1.0; rights holder's worldwide public-domain dedication | Rights candidate cleared; binary still not acquired; cropped derivative source relationship recorded |
| `leontiev` | Алексей Леонтьев | Photograph by Vladimir Musaelyan/TASS, Moscow, 29 March 1963; 4,000 × 3,129 JPEG | Net-Film individual licence shown at EUR 23; no grant obtained | Blocked pending explicit budget approval and confirmation of licence scope |
| `rubinstein` | Сергей Рубинштейн | Portrait image is exposed by the Archive of the Russian Academy of Sciences person record; personal file F.411, Op.4a, D.141 | Photographer/date/reuse rights not stated | Identity/source candidate found; permission required; do not copy or publish yet |
| `geertz` | Клиффорд Гирц | Institute for Advanced Study archive portrait by Linda Troeller, 1985; repository provides JPEG and MD5 checksum | CC BY 4.0; IAS owns copyright and explicitly licenses with attribution | Rights candidate cleared; binary still not acquired; archive attribution required |

### Source pages

Direct original-file URLs were resolved from the Commons file pages where available; these are provenance references, not evidence that HLA has downloaded or archived the bytes.

- Kant: https://commons.wikimedia.org/wiki/File:Immanuel_Kant_portrait_c1790.jpg
- Darwin: https://commons.wikimedia.org/wiki/File:Charles_Darwin_seated.jpg
- Scheler: https://commons.wikimedia.org/wiki/File:Max_Scheler.jpg
- Boas: https://commons.wikimedia.org/wiki/File:FranzBoas.jpg (Canadian Museum of History collection item 79-796)
- Vygotsky (preferred research candidate): https://commons.wikimedia.org/wiki/File:Lev_Vygotsky.1923.png
- Cassirer: https://commons.wikimedia.org/wiki/File:Ernst_Cassirer.jpg (CARP source; confirmation required)
- Elias: https://commons.wikimedia.org/wiki/File:Norbert_Elias,_1987_(cropped).jpg
- Leontiev: https://www.net-film.ru/en/photo-115128/
- Rubinstein: https://isaran.ru/?guid=D5DFEF4D-A960-AF17-923C-6011872DA16F&q=ru/person (ARAN record; permission required)
- Geertz: https://albert.ias.edu/entities/archivalmaterial/eefde79c-c0d9-4adb-a014-0abe3212610c

## 5. Editorial decision

This research pass has not yet produced ten acquired and approved primary portraits. It has resolved direct original-file URLs for several candidates and improved source attribution. The register distinguishes rights-cleared candidates from items still blocked by unresolved territorial rights, incomplete provenance, permission requirements, or an unacquired commercial licence. No binary files have been acquired in this execution environment.

No “10 of 10 approved” claim is made. The initial shortlist is:
- stronger rights candidates: Kant, Darwin, Elias, Geertz (source/rights records located; binaries still pending acquisition);
- candidates requiring further source/territory review: Boas, Vygotsky;
- blocked pending rights confirmation: Scheler (EU-only anonymous-work term) and Cassirer (CARP-specific rights basis unclear);
- blocked pending action: Leontiev (EUR 23 individual licence not acquired); Rubinstein (ARAN portrait located, but permission required).

## 6. Metadata contract for each asset

The content manifest records the following fields:

- `author_id` — stable author identifier used by the prototype;
- `asset_id` — stable identifier for the image record;
- `depicted_person` — verified person depicted;
- `image_type` — photograph, painting, drawing, engraving, or `ai_reconstruction`;
- `creator` — photographer/artist, or `unknown`;
- `date_created` — exact or approximate image date, or null;
- `source_institution` — archive, museum, library, or collection;
- `source_page_url` — canonical item/file page;
- `original_file_url` — direct original file URL, populated only after verification;
- `license` — exact licence/rights label;
- `rights_scope` — jurisdictions and limitations;
- `attribution` — required credit statement;
- `modification_note` — crop/resize/conversion disclosure;
- `generation_metadata` — required for AI reconstructions: provider/model or system, creation date, prompt/reference summary, operator, and explicit synthetic-content disclosure; do not invent source institution, photographer, archival date, or historical licence.
- `asset_status` — research/rights status;
- `is_primary` — true only after editorial approval.

The accompanying JSON file is a prototype content manifest, not a canonical database schema.

## 7. Display rules

- Use a consistent portrait frame in author cards; preserve the source aspect ratio with a documented, non-destructive crop.
- The full author page may show the full uncropped image and source/rights details.
- Never stretch an image or crop out meaningful identifying context.
- Provide descriptive alt text (for example, “Исторический фотографический портрет Льва Выготского”).
- If no cleared historical portrait exists, HLA may use a separately registered `ai_reconstruction` asset with a visible “AI-реконструкция” label. If no approved reconstruction exists, retain the initials fallback. Never present a reconstruction as an authentic photograph.
- A compact popover may show a small portrait; the full profile should expose source attribution and, where practical, a link to the original archive item.
- Mobile bottom-sheet behavior remains as approved in design 0.5; portrait integration must not alter the interaction model.

## 8. Acceptance gates

The package can be marked **Ready for content integration** only when:
1. each selected image has a verified identity and source;
2. rights status is cleared for intended publication territories and intended use;
3. original file is obtained and checksum recorded;
4. attribution text is prepared;
5. image dimensions, format, and crop are reviewed;
6. all ten author records have either an approved primary image or an explicitly accepted no-image disposition.

The UI integration is a separate implementation task and must be followed by desktop/mobile, keyboard, accessibility, fallback, and regression checks.

## 10. Source file metadata

The JSON manifest records the dimensions and source file size reported by each source page. Where the source page exposes an integrity checksum, it is recorded as `source_file_metadata.checksum` (Elias: SHA-1; Geertz: MD5). These are source-reported checksums, not locally computed hashes of HLA-acquired files. HLA SHA-256 remains null until the original binary is actually downloaded and verified.

## 11. Asset acquisition execution note

Direct image URLs and source metadata were resolved for Kant, Darwin, Scheler, Boas, Vygotsky (higher-resolution 1923 candidate), Cassirer, and Elias. The ARAN record exposes a Rubinstein portrait URL; the Net-Film/TASS record exposes Leontiev's commercial image and price; the IAS record identifies Geertz's archive JPEG and its MD5. However, this execution environment has no outbound network access from the repository/container workspace, so original binary downloads, derivative generation, SHA-256 checksums, and repository asset commits could not be performed. The manifest explicitly records `downloaded: false` and null SHA-256 values; no image is represented as acquired. Do not treat a source URL or web preview as an archived asset.

## 9. References

Research evidence was checked against the individual Wikimedia Commons file pages for Kant, Darwin, Scheler, Boas, Vygotsky and Cassirer; the Nationaal Archief record embedded in the Elias file page; the Institute for Advanced Study archive record for Geertz; the Net-Film/TASS licensing page for Leontiev; and the Archive of the Russian Academy of Sciences person record for Rubinstein. The original item/file page, not a search-result thumbnail, is the controlling reference for each image's metadata and reuse terms.


## 12. Acquisition and processing implementation package

The implementation package is maintained in `docs/content/author-visual-library/`. It includes acquisition planning, rights-clearance requirements, permission request templates, pipeline specification, manifest schema, integration contract, acceptance criteria and operational README. The executable tooling is `scripts/author_visual_library.py`, with tests under `tests/test_author_visual_library.py`.

The pipeline is fail-closed: an asset cannot be processed until its manifest explicitly records cleared rights, verified acquisition, permission for derivatives and processing, and a rights-evidence reference. The current ten-record manifest has not yet been upgraded with those approvals; all originals remain unacquired and all local SHA-256 values remain null. No permission request or paid licence purchase is represented as completed.

A GitLab CI validation job has been added. Its actual execution and logs must be reviewed before any test result is reported. The package remains a Draft and does not authorise UI integration or changes to the canonical/physical data model.


## 13. Institutional rights-routing update

The rights documentation now includes official contact routing for ARAN, Canadian Museum of History, IAS Archives Center, World Phenomenology Institute, Net-Film and UCL Special Collections. This does not constitute permission. In particular, UCL's published Special Collections guidance says reuse/distribution requires written permission; IAS warns that physical/digital archival custody does not automatically transfer third-party copyright; Canadian Museum of History distinguishes museum-owned and third-party materials. Darwin, Geertz and Boas therefore retain item-specific rights gates pending direct confirmation.

The derivative pipeline now embeds a clean EXIF rights/provenance block in WebP outputs (credit, creator where known, licence, source URL) and avoids copying source device/location metadata. Tests cover the required metadata. GitLab CI has not executed because GitLab account identity verification is required to run CI jobs.


## 13. Alternative candidates and manifest revision

The manifest is now `1.0.0-draft.4` and contains 13 candidate asset records across the same ten authors. Three alternatives were added: AKG11334 for Max Scheler (paid licence quote required), a 1908 *Popular Science Monthly* portrait for Franz Boas (US public-domain claim only; unknown creator), and a Minya Diez-Dührkoop portrait of Ernst Cassirer at DLA Marbach (written publication permission required). The separate alternative-source research file records why the Boas dissertation title page was rejected and why the new candidates remain unapproved.

The manifest is validated against `docs/content/author-visual-library/ASSET_MANIFEST.schema.json`. The CI job runs schema/structural validation and unit tests. The existing default-branch GitLab Pages deployment is preserved as a separate job. CI execution remains pending GitLab account identity verification.


## 14. Controlled acquisition command

The CLI now supports an explicit `acquire` operation. It will only download an asset when the record has cleared rights, an owner-approved acquisition state, `acquisition_allowed=true`, a rights evidence reference, an HTTPS original URL, licence and attribution, and the operator supplies `--confirm-download`. It verifies image type, dimensions and any source-provided checksum, computes local SHA-256, preserves the original bytes and writes a JSON acquisition receipt. The current draft records do not satisfy this gate, so no image can be downloaded until each candidate is individually approved.


## 15. Owner-approved AI reconstruction policy addendum (2026-12-19)

The project owner explicitly authorises a distinct `ai_reconstruction` asset type. This does not relax third-party rights requirements for historical assets. AI assets must carry `generation_metadata` (provider/model, generation date, prompt/reference summary, operator, and disclosure text), must be labelled in every UI context where the image appears, and must not claim a photographer, archive, source institution, capture date, or third-party licence. Any supplied reference images must themselves be authorised for the intended use. Generated portraits are interpretive illustrations, not evidence of exact historical appearance. The existing initials fallback remains available when no approved asset exists.
