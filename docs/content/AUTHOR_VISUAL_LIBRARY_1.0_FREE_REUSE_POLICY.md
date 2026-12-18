# HLA Author Visual Library 1.0 — Free-Reuse Policy Decision

**Decision:** 2026-12-19  
**Status:** Approved by project owner  
**Applies to:** all ten author portrait records in Author Visual Library 1.0

## 1. Binding selection rule

HLA will use only authentic historical photographs, paintings, drawings, or engravings that any third party may reuse without contacting an archive, author, photographer, estate, publisher, or other rights holder and without paying a fee or obtaining individual approval.

Accepted rights bases:
- CC0 1.0 Universal;
- an explicit, standard Creative Commons public license that permits commercial use and derivatives (CC BY 4.0, CC BY-SA 4.0, or an equivalent clearly identified version);
- Public Domain / Public Domain Mark only where the source record provides a sufficiently clear, worldwide no-known-restrictions basis. A country-specific or US-only public-domain assertion is not enough for this project-wide rule.

Rejected:
- permission-required, research-only, educational-only, non-commercial (NC), no-derivatives (ND), paid stock, archive terms requiring a request, unclear or conflicting rights statements, and public-domain status limited to one territory where worldwide reuse is not established.
- no direct hotlinking to third-party image files in author cards.
- no unlabelled AI-generated, reconstructed, or lookalike portraits. AI reconstructions are permitted only as a separate, owner-authorised asset class under the mandatory disclosure and provenance controls in §7.

A source page being publicly viewable, downloadable, or hosted on Wikimedia Commons is not by itself a reuse license. Record the exact license/rights statement and its URL for each chosen file. Attribution must be retained where required. HLA will preserve source files and create derivatives only where the applicable license permits it.

## 2. Operational consequence

No permission-request campaign, archive correspondence, or paid license purchase is in scope. Do not contact rights holders for exceptions. If an author has no candidate meeting this policy after reasonable search, keep the author record and use the existing initials/no-image fallback. Do not weaken the policy to fill all ten portraits.

## 3. Preliminary candidate disposition

This table is a research triage, not final legal approval or proof that HLA has downloaded any file.

| Author | Candidate / evidence | Preliminary disposition |
|---|---|---|
| Immanuel Kant | Commons engraving after Döbler, J. L. Raab, before 1899; Commons file page identifies faithful reproduction of PD artwork and PDM 1.0: https://commons.wikimedia.org/wiki/File:Immanuel_Kant_(portrait).jpg | Retain as candidate; verify full source-country and global rights statement at intake. |
| Charles Darwin | Maull & Fox photograph c.1854; Commons page states PD in source country and US and PDM 1.0: https://commons.wikimedia.org/wiki/File:Charles_Darwin_seated.jpg | Retain as candidate; record exact rights statement and attribution. |
| Max Scheler | Anonymous image in 1933–1939 encyclopedia; Commons page describes EU anonymous-work term only: https://commons.wikimedia.org/wiki/File:Max_Scheler.jpg | Reject: rights basis is territorial, not a clear worldwide grant. Search for an openly licensed alternative; otherwise initials. |
| Franz Boas | Existing Commons candidate is described as US public domain and may not be PD outside the US: https://commons.wikimedia.org/wiki/File:FranzBoas.jpg. A 1908 portrait scan is also identified as US PD: https://commons.wikimedia.org/wiki/File:PSM_V72_D292_Franz_Boas.png | Reject these candidates under the worldwide rule unless a distinct global license/PD basis is established. Search for CC0/CC BY/CC BY-SA alternative; otherwise initials. |
| Lev Vygotsky | 1923 photograph; Commons marks PDM 1.0 and PD, but page also contains territorial caveats: https://commons.wikimedia.org/wiki/File:Lev_Vygotsky.1923.png | Hold; accept only if the project rights review confirms the PDM/global basis is adequate under this policy. Otherwise search for openly licensed alternative or use initials. |
| Ernst Cassirer | Commons candidate cites CARP source, whose rights basis may be CARP property, PD, or permission; specific file basis is unclear: https://commons.wikimedia.org/wiki/File:Ernst_Cassirer.jpg | Reject: unclear/permission-dependent provenance. Search for a clear CC0/CC BY/CC BY-SA or global PD alternative; otherwise initials. |
| Norbert Elias | Rob Bogaerts/Anefo photograph, 22 June 1987; CC0 1.0, worldwide public-domain dedication: https://commons.wikimedia.org/wiki/File:Norbert_Elias,_1987_(cropped).jpg | Retain as strong candidate. |
| Alexei Leontiev | Prior candidate is a paid TASS/Net-Film license; not acceptable under this policy. | Reject paid candidate. Search only for CC0/CC BY/CC BY-SA or clear worldwide PD alternative; otherwise initials. |
| Sergei Rubinstein | ARAN archive record does not state a reusable license: https://isaran.ru/?guid=D5DFEF4D-A960-AF17-923C-6011872DA16F&q=ru/person | Reject archive candidate absent an explicit open license. Search for openly licensed alternative; otherwise initials. |
| Clifford Geertz | IAS archive identifies a CC BY license with attribution for its 1985 portrait: https://albert.ias.edu/entities/archivalmaterial/eefde79c-c0d9-4adb-a014-0abe3212610c. Commons dust-jacket portrait claims US book-jacket PD: https://commons.wikimedia.org/wiki/File:Photo_of_Clifford_Geertz_on_dust_jacket_of_The_Interpretation_of_Cultures.jpg | Prefer IAS CC BY candidate only after confirming the source's CC BY grant is the standard license and does not impose a separate research-only restriction. Reject US-only book-jacket PD for worldwide use. |

## 4. AI reconstruction policy (separate from free-reuse historical assets)

The owner has authorised an additional `ai_reconstruction` asset type. This is not a historical source and is not governed by an invented archive licence. Each record must identify the generation provider/model (or disclose that it is unknown), generation date, operator, concise prompt/reference summary, and the exact disclosure `AI-реконструкция`. The UI must show that disclosure adjacent to the image and include it in accessible text. Do not state or imply that the image is a photograph, an archival reproduction, or an exact likeness. Do not invent a photographer, historical image date, source institution, source page, or third-party rights grant. If third-party reference material was used, its rights must be independently cleared. Store the generated original and its derivatives with SHA-256 and provenance receipts; allow derivatives only as a technical processing permission for the generated asset. The initials fallback remains valid.

## 5. Asset intake and processing gates

For each selected image:
1. Save the canonical source page, direct original-file URL, creator, image date, depicted-person identification, and exact license/rights statement.
2. Download the original file into HLA-controlled storage; do not treat a preview or URL as an acquired asset.
3. Record retrieval timestamp, filename, MIME type, byte size, dimensions, and locally computed SHA-256.
4. Verify that the downloaded bytes match any source-provided checksum where available.
5. Preserve the original unchanged. Create derivatives separately and only if the license permits adaptation.
6. Record derivative parameters, tool versions, output checksums, and required attribution.
7. Run visual identity, crop, integrity, metadata, and license checks before marking an asset approved.

No asset may be marked acquired, approved, or primary until its binary file is present and all gates pass.

## 5. Scope boundaries

This historical free-reuse decision remains binding for third-party assets. On 2026-12-19 the owner separately authorised prototype UI integration for the new AI-reconstruction asset class and its mandatory disclosure. No canonical data-model, SQL/DDL, migration, or production integration changes are authorised. The initials fallback remains valid.

## 6. Work log

- 2026-12-19: Owner narrowed the rights policy to freely reusable assets only; removed permission requests and paid licenses from scope.
- 2026-12-19: Adopted worldwide, no-individual-permission selection rule; territorial-only and ambiguous rights candidates are excluded or held.
- 2026-12-19: No binaries downloaded and no local SHA-256 hashes generated by this decision record. Acquisition remains pending a network-enabled execution environment.


## 2026-12-19 research addendum

The initial candidate triage is superseded by the current manifest `1.0.0-draft.5` and `docs/content/author-visual-library/FREE_REUSE_SOURCE_RESEARCH_2026-12-19.md`. New qualifying candidates: Kant, Rijksmuseum RP-P-1886-A-10329 (CC0 1.0); Max Scheler, Rudolf Großmann 1925 drawing (CC BY 4.0). Darwin and Elias remain qualifying PD/PDM and CC0 candidates. Geertz IAS 1992 portrait is listed CC BY 4.0, with binary endpoint pending. Boas, Vygotsky, Cassirer, Leontiev and Rubinstein remain without an accepted asset in this research pass. Rights-cleared status is not asset acquisition or final visual approval.


## 7. Owner decision record — AI reconstructions

On 2026-12-19 the project owner expressly approved AI reconstructions as a distinct, explicitly disclosed asset category. This is a scoped exception to the former authentic-historical-only rule, not a waiver of the free-reuse requirements for third-party historical material. The five authors without accepted historical portraits may receive generated editorial reconstructions after provenance and visual review.
