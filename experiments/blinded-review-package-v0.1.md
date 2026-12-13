# Blinded Reviewer Package v0.1

**Status:** Generator and automated checks implemented; package generation is automated; independent human reviews have not yet been collected.

## Purpose

Prepare a catalog-blinded review bundle for the four checksum-verified Met reference images. The package contains renamed image files, rubric JSON/guide, reviewer instructions, and an empty submission template. It excludes artist, title, date, object number, source-page URL, institutional curatorial note, and the alias-to-object identity key.

The package is catalog-blinded, not anonymous or guaranteed to prevent identification. A reviewer may recognize a work from visual familiarity, inscriptions, seals, or external image search. Reviewers must disclose recognition and avoid looking up the works. The study coordinator retains the identity key separately and should not reveal it until independent ratings are locked.

## Build locally

From the repository root:

```bash
python scripts/build_blinded_review_pack.py \
  --output-zip dist/blinded-review-pack-v0.1.zip \
  --identity-key private/blinded-review-key-v0.1.json
```

The builder verifies each image's SHA-256 and byte count against the acquired manifest before packaging. It writes the alias key separately from the reviewer ZIP. Do not upload, email, or otherwise distribute the identity-key file to reviewers.

## Automated artifact

The GitHub Actions workflow `.github/workflows/prepare-blinded-review-pack.yml` builds the reviewer ZIP on research-branch updates affecting the inputs, or by manual dispatch. It uploads only `blinded-painting-review-pack-v0.1.zip` as a 30-day Actions artifact. The identity key is written to the ephemeral runner's /tmp/private directory and is not uploaded or committed.

To retrieve the package, open the successful workflow run and download the artifact named `blinded-painting-review-pack-v0.1`.

## Reviewer submission

Each reviewer independently completes `review-template.json`, provides a study pseudonym, timestamp, dimension-specific 1–5 scores with written rationales, and any unassessable dimensions. Reviewers should not discuss ratings before submitting. The coordinator should preserve each original submission unchanged, validate it, record its SHA-256, and store it as a separate human annotation record.

Do not treat the four-image pilot as representative of Chinese landscape painting. Do not assign train/development/validation/test splits or tune the system against these images until a larger sampling protocol and held-out evaluation plan are approved. No ratings are included in this repository at this stage.
