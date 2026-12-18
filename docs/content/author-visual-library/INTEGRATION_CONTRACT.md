# Integration Contract — Author Portrait Assets

**Status:** Preparation only; no UI implementation authorised by this document  
**Version:** 1.0.0

## 1. Boundary

This contract prepares the content package for a later, separately approved UI change. It does not change the author popover, author card, canonical domain model, physical schema, SQL, DDL, or migrations.

## 2. Input

The UI consumes a stable author-to-asset mapping from the content manifest. It must not fetch images from third-party source pages at runtime. Public image URLs, when eventually introduced, must point to HLA-controlled asset storage/CDN and must be versioned or content-addressed.

## 3. Selection

- At most one asset per author is marked `is_primary=true` for a given release.
- Primary selection requires `integration_ready` status.
- Alternate images may be shown only when individually rights-cleared and editorially approved.
- An asset with pending, blocked, expired, or unknown rights must never be selected by runtime code.

## 4. Fallback and accessibility

- If no approved primary image exists, preserve the existing initials fallback.
- Provide meaningful alt text in the interface language.
- Do not use a generic or generated face as fallback.
- Preserve image aspect ratio; use `object-fit: contain` or a reviewed crop strategy.
- Avoid layout shift by reserving image dimensions/aspect ratio.
- Lazy-load below-the-fold images; do not lazy-load the primary image if it is the page's main LCP element without performance review.
- Image failure must not break the author card/popover.

## 5. Attribution

Where required, display a concise credit adjacent to the image or in an accessible source/rights detail view. The full attribution, licence name/version, licence URL, source institution, and modification statement must remain available in author detail metadata.

## 6. Later UI acceptance

A future UI MR must include desktop/mobile screenshots or equivalent visual evidence, keyboard and screen-reader checks, fallback tests, image-load failure tests, source/attribution visibility tests, and regression tests for existing author popover behavior.
