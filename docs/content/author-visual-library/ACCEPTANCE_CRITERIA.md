# Acceptance Criteria — HLA Author Visual Library 1.0

A package can be accepted as **Ready for Integration** only when all mandatory criteria below pass or an explicit no-image disposition is recorded for the relevant author.

## A. Identity and provenance

- [ ] All ten author IDs match the approved author records.
- [ ] Every selected image depicts the intended person; identity evidence is recorded.
- [ ] Creator/photographer is recorded or explicitly unknown.
- [ ] Original source institution, object ID, canonical page, and acquisition route are recorded.
- [ ] No AI-generated, reconstructed, lookalike, or wrong-person image is included.

## B. Free-reuse rights

- [ ] Every selected image is CC0 1.0, CC BY / CC BY-SA allowing commercial use and derivatives, or sufficiently clear worldwide Public Domain.
- [ ] Licence/rights statement applies to the exact image/object and its binary.
- [ ] Commercial reuse, public display, hosting, redistribution and derivatives are permitted under the applicable licence.
- [ ] Required attribution, licence link, and modification notice are recorded.
- [ ] No individual permission, paid licence, research-only restriction, NC/ND condition, or territorial-only PD claim is relied upon.
- [ ] Any ambiguous rights record is excluded, not waived.
- [ ] Authors without qualifying images retain the initials fallback.

## C. Original acquisition and integrity

- [ ] Original bytes are stored in HLA-controlled, backed-up storage.
- [ ] Original filename, format, MIME type, dimensions, byte length, and UTC acquisition timestamp are recorded.
- [ ] Local SHA-256 is computed from acquired bytes.
- [ ] Source checksum, if provided, is independently verified using its stated algorithm.
- [ ] Original file decodes successfully and is not corrupted.
- [ ] Duplicate detection has been run.

## D. Derivatives and visual quality

- [ ] Derivatives are generated from the verified original.
- [ ] No upscaling, face reconstruction, identity-changing retouch, or unapproved crop is applied.
- [ ] Aspect ratio and output dimensions match the processing profile.
- [ ] Derivatives decode successfully and have SHA-256 hashes.
- [ ] Creator/rights metadata is preserved where appropriate.
- [ ] Visual review confirms correct identity, acceptable quality, and no harmful crop.

## E. Metadata and automation

- [ ] Manifest validates against the versioned schema.
- [ ] Every file path resolves inside the package or approved HLA storage.
- [ ] Manifest rights states agree with source records and licence evidence.
- [ ] Every derivative references its original asset ID and input SHA-256.
- [ ] Pipeline scripts and dependencies are versioned.
- [ ] Validation and processing reports are retained.
- [ ] A clean rerun is documented.

## F. Integration readiness

- [ ] Each author has one approved primary portrait or a documented no-image disposition.
- [ ] The UI integration contract is complete.
- [ ] Public asset paths are HLA-controlled; no runtime dependency on external archive URLs remains.
- [ ] Attribution data is available to the UI.
- [ ] The existing initials fallback remains valid.
- [ ] No UI, canonical model, physical schema, SQL/DDL, or migration changes are included in this asset-library acceptance.

## G. Final sign-off

- [ ] All blocking defects are closed.
- [ ] Open non-blocking issues are listed with owner and due condition.
- [ ] Final report identifies exact manifest version, asset count, acquired count, rights-cleared count, no-image count, and checksums.
- [ ] Owner explicitly accepts the package for the stated release scope.
