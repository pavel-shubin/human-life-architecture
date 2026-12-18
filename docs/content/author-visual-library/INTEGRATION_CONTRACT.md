# Integration Contract — Author Portrait Assets

**Status:** Owner-authorised prototype UI implementation; no canonical model or production database changes  
**Version:** 1.0.0

## 1. Boundary

This contract authorises prototype display of approved historical portraits and explicitly labelled AI reconstructions in author cards, profiles and popovers. It does not change the canonical domain model, physical schema, SQL, DDL, or migrations.

## 2. Input

The UI consumes a stable author-to-asset mapping from the content manifest. It must not fetch images from third-party source pages at runtime. Public image URLs, when eventually introduced, must point to HLA-controlled asset storage/CDN and must be versioned or content-addressed.

## 3. Selection

- At most one asset per author is marked `is_primary=true` for a given release.
- Primary selection requires `integration_ready` status.
- Alternate historical images may be shown only when individually rights-cleared and editorially approved. AI reconstructions require the separate owner-approved `ai_reconstruction` type, complete generation metadata, and editorial approval.
- An asset with pending, blocked, expired, or unknown rights must never be selected by runtime code.

## 4. Fallback and accessibility

- If no approved primary image exists, preserve the existing initials fallback.
- Provide meaningful alt text in the interface language. For AI assets, include the phrase “AI-реконструкция” in visible adjacent text and accessible text.
- Do not use a generic or unlabelled generated face as fallback. An approved AI reconstruction may be displayed only as a selected asset with a persistent disclosure label; it is not a fallback placeholder.
- Preserve image aspect ratio; use `object-fit: contain` or a reviewed crop strategy.
- Avoid layout shift by reserving image dimensions/aspect ratio.
- Lazy-load below-the-fold images; do not lazy-load the primary image if it is the page's main LCP element without performance review.
- Image failure must not break the author card/popover.

## 5. Attribution

Where required, display a concise credit adjacent to the image or in an accessible source/rights detail view. The full attribution, licence name/version, licence URL, source institution, and modification statement must remain available in author detail metadata.

## 6. Later UI acceptance

A future UI MR must include desktop/mobile screenshots or equivalent visual evidence, keyboard and screen-reader checks, fallback tests, image-load failure tests, source/attribution visibility tests, and regression tests for existing author popover behavior.


## 7. AI reconstruction rendering

When `image_type` is `ai_reconstruction`, render the exact visible badge/text `AI-реконструкция` adjacent to the image (not only in a tooltip or metadata drawer). Include the disclosure in accessible name/alt text. Keep source/rights detail distinct from historical attribution: show generation provider/model and date, and state that the image is an interpretive AI reconstruction. Never render fabricated photographer, archive, capture date, or historical licence fields. If generation metadata is incomplete, do not render the image; use initials.
