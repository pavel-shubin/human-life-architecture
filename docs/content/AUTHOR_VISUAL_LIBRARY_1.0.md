# HLA Author Visual Library 1.0

**Status:** Draft — research and metadata baseline  
**Version:** 1.0.0-draft.1  
**Date:** 2026-12-18  
**Scope:** Ten authors associated with the research basis for article 1.2, *Человек в системе научного и философского знания*.

## 1. Purpose

Create a provenance-first collection of authentic portraits for HLA author profiles, article references, and the future “Люди и идеи” gallery.

Permitted image types: historical photographs, paintings, drawings, and engravings. AI-generated or reconstructed faces are prohibited. An image must never be published as an author's portrait unless the depicted person and the image's provenance are sufficiently established.

This document is a content/asset register for the prototype and editorial workflow. It does not create or approve database tables, migrations, or a production data model.

## 2. Current implementation baseline

The GitLab repository contains prototype v0.6.1. The author popover already renders author metadata and currently displays initials in the portrait area. The author records are held in `prototype/v0.6.1/src/data/content.js`; the behavior is implemented in `prototype/v0.6.1/src/ui/author-popover.js`.

The current project state records Stage 3 (data model) as In Progress and production implementation as not started. Therefore this package is deliberately limited to editorial documentation and a prototype content manifest. It does not modify the existing UI, canonical domain model, physical model, or database.

## 3. Asset acceptance rules

1. Authentic image only; no generated or synthetic face.
2. Verify that the image actually depicts the intended author.
3. Record the creator/photographer or explicitly record “unknown”; never infer authorship.
4. Record the image date or a justified approximate date, source institution/archive, canonical source page, and exact reuse license/rights statement.
5. Record jurisdictional limits. “Public domain” in one jurisdiction is not assumed to mean public domain worldwide.
6. Preserve the downloaded source file unchanged. Derivatives (crop, resize, WebP/JPEG conversion) are separate files and must retain a link to the original asset.
7. Do not download, mirror, or publish an image where the rights statement is unclear or a required licence has not been obtained.
8. Do not mark a candidate as the approved primary portrait until editorial and rights review is complete.
9. Credit the photographer/artist and institution exactly as required by the licence; link to the licence and indicate modifications where required.
10. Re-check source availability and licence terms before public release.

## 4. Candidate register

| Author ID | Author | Candidate and provenance | Rights / licence | Status |
|---|---|---|---|---|
| `kant` | Иммануил Кант | Painted portrait c.1790; anonymous painter; Wikimedia Commons file page | Public domain; Commons page states PD in source country and US | Candidate; verify source-country details at asset intake |
| `darwin` | Чарльз Дарвин | Photograph c.1854; Maull & Fox; source credited to UCL Digital Collection | Public domain | Candidate; strong high-resolution source |
| `scheler` | Макс Шелер | Portrait published no later than 1939 in *De katholieke encyclopaedie*; author unknown | Commons states expired copyright in the EU for anonymous work; jurisdiction-limited | Candidate only for territories where PD status is confirmed; do not assume worldwide clearance |
| `boas` | Франц Боас | Historical portrait file “FranzBoas.jpg”; Commons records public-domain status | Public domain in source country and US according to file page; creator/date need further archival confirmation | Candidate; provenance metadata incomplete |
| `vygotsky` | Лев Выготский | Historical portrait; credited to The Vygotsky Project; image dated before 1934 | CC BY-SA 3.0 | Candidate; low resolution (225 × 321); find a better source before using as primary |
| `cassirer` | Эрнст Кассирер | Historical portrait c.1935; Commons file page credits the Center for Advanced Research in Phenomenology (CARP) and links to the CARP gallery | Commons marks the file Public Domain / PDM and includes a US PD tag; verify the underlying source and jurisdictional basis at intake | Candidate; provenance is improved but photographer and original archive record remain incomplete |
| `elias` | Норберт Элиас | Photograph dated 22 June 1987; Rob Bogaerts / Nationaal Archief; Wikimedia Commons | CC0 | Candidate; strong high-resolution source |
| `leontiev` | Алексей Леонтьев | TASS / Net-Film photograph by Vladimir Musaelyan, dated 29 March 1963 | Commercial individual licence displayed at EUR 23; no licence acquired | Not cleared; do not use unless a licence is separately approved and purchased |
| `rubinstein` | Сергей Рубинштейн | No sufficiently verified, reusable portrait located in this research pass | Not established | Open; keep initials/no portrait until a verified source is found |
| `geertz` | Клиффорд Гирц | Institute for Advanced Study archive portrait by Linda Troeller, 1985 | CC BY 4.0; IAS owns copyright and licenses the image with attribution for research use | Candidate; follow IAS attribution and CC BY 4.0 requirements |

### Source pages

- Kant: https://commons.wikimedia.org/wiki/File:Immanuel_Kant_portrait_c1790.jpg
- Darwin: https://commons.wikimedia.org/wiki/File:Charles_Darwin_seated.jpg
- Scheler: https://commons.wikimedia.org/wiki/File:Max_Scheler.jpg
- Boas: https://commons.wikimedia.org/wiki/File:FranzBoas.jpg
- Vygotsky: https://commons.wikimedia.org/wiki/File:Lev_Vygotsky_1896-1934.jpg
- Cassirer: https://commons.wikimedia.org/wiki/File:ErnstCassirer.jpg
- Elias: https://commons.wikimedia.org/wiki/File:Norbert_Elias,_1987_(cropped).jpg
- Leontiev: https://www.net-film.ru/en/photo-115128/
- Rubinstein: no approved source yet
- Geertz: https://albert.ias.edu/entities/archivalmaterial/eefde79c-c0d9-4adb-a014-0abe3212610c

## 5. Editorial decision

This research pass has not yet produced ten cleared primary portraits. The register intentionally distinguishes usable candidates from assets blocked by low resolution, incomplete provenance, jurisdictional restrictions, or unacquired commercial licences.

No “10 of 10 approved” claim is made. The initial shortlist is:
- high-priority candidates: Kant, Darwin, Elias, Geertz;
- candidates requiring further source/territory review: Scheler, Boas, Vygotsky;
- candidate requiring provenance review: Cassirer;
- blocked or not yet sourced: Leontiev (commercial licence not acquired), Rubinstein (no verified reusable source yet).

## 6. Metadata contract for each asset

The content manifest records the following fields:

- `author_id` — stable author identifier used by the prototype;
- `asset_id` — stable identifier for the image record;
- `depicted_person` — verified person depicted;
- `image_type` — photograph, painting, drawing, or engraving;
- `creator` — photographer/artist, or `unknown`;
- `date_created` — exact or approximate image date, or null;
- `source_institution` — archive, museum, library, or collection;
- `source_page_url` — canonical item/file page;
- `original_file_url` — direct original file URL, populated only after verification;
- `license` — exact licence/rights label;
- `rights_scope` — jurisdictions and limitations;
- `attribution` — required credit statement;
- `modification_note` — crop/resize/conversion disclosure;
- `asset_status` — research/rights status;
- `is_primary` — true only after editorial approval.

The accompanying JSON file is a prototype content manifest, not a canonical database schema.

## 7. Display rules

- Use a consistent portrait frame in author cards; preserve the source aspect ratio with a documented, non-destructive crop.
- The full author page may show the full uncropped image and source/rights details.
- Never stretch an image or crop out meaningful identifying context.
- Provide descriptive alt text (for example, “Исторический фотографический портрет Льва Выготского”).
- If no cleared portrait exists, retain the existing initials fallback. Never substitute a lookalike or generated image.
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

## 9. References

Research evidence was checked against the individual Wikimedia Commons file pages, the Institute for Advanced Study archive record for Clifford Geertz, and the Net-Film/TASS licensing page for Alexei Leontiev. The file page, not a search-result thumbnail, is the controlling reference for each image's metadata and reuse terms.
