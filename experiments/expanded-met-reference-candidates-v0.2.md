# Expanded Met Landscape Candidate Set v0.2

**Status:** Six catalog records curated, acquired, checksum-verified, decoded, and feature-analyzed in hosted workflow run 2; downloadable artifact retained for 30 days  
**Date:** 2026-12-14

## Purpose

The original four-image starter collection is too small and narrow for any meaningful evaluation. This version adds six candidate records from The Metropolitan Museum of Art's Chinese landscape painting collection. The file `knowledge/reference-candidates-met-v0.2.json` is a separate candidate manifest; it does not overwrite the v0.1 curated or acquired manifests.

## Candidate records

All six object pages currently display Public Domain status and identify the works as Chinese landscapes:

| Met object | Artist | Period / date | Medium |
|---|---|---|---|
| [2024.549.44](https://www.metmuseum.org/art/collection/search/737778) | Wu Guxiang | Qing | Hanging scroll; ink and color on paper |
| [2024.549.14](https://www.metmuseum.org/art/collection/search/737742) | Hu Zhang | Qing | Hanging scroll; ink and color on paper |
| [2024.549.31](https://www.metmuseum.org/art/collection/search/737762) | Ren Xiong | Qing | Hanging scroll; ink and color on paper |
| [1986.267.11](https://www.metmuseum.org/art/collection/search/36151) | Tang Yifen | Qing | Hanging scroll; ink and color on paper |
| [1986.267.34](https://www.metmuseum.org/art/collection/search/36163) | Hu Yuan | Qing | Hanging scroll; ink and color on paper |
| [1986.267.67](https://www.metmuseum.org/art/collection/search/36180) | Xu Xiang | Qing, dated 1889 | Hanging scroll; ink and color on paper |

The catalog page, artist, date/period, medium, dimensions, and object number are institutional metadata. They are not direct visual annotations. The set is still a convenience sample from one institution and one broad tradition; it is not representative of Chinese landscape painting as a whole.

## Dynamic image resolution and rights check

The candidate manifest stores each Met object ID rather than guessing an IIIF image identifier. The Met API returns primary-image URLs on `images.metmuseum.org` (not the IIIF API host); the acquisition adapter validates that CDN host and the `/CRDImages/` path separately from the IIIF endpoint. During acquisition, `scripts/acquire_met_references.py`:
1. requests the official Met object API record;
2. requires the returned object ID to match;
3. requires `isPublicDomain=true`;
4. requires a non-empty `primaryImage` on the approved Met IIIF host/path;
5. checks the returned object page against the curated source page when supplied;
6. downloads the image, validates media type/signature and size, and records SHA-256 and byte count.

The API's primary image URI is resolved at acquisition time and recorded in the acquired manifest. No image has been considered acquired merely because a catalog record was added.

## Workflow

The manual/push GitHub Actions workflow `Acquire expanded Met landscape candidates` downloads the six images into a temporary workflow workspace, verifies their file integrity and metadata, extracts the same descriptive pixel features used by the v0.1 collection, and uploads a 30-day ZIP artifact. It does not commit binary images or acquired manifests automatically.

After a successful run, inspect the artifact and its manifest before deciding whether to promote any records into a versioned research dataset. Keep all records `metadata_only` and `evaluation_split=unassigned` until independent human annotation and a leakage-aware sampling plan exist.

## Limitations

- Catalog Public Domain status is rechecked through the Met API, but this is not legal advice.
- A successful download proves that the software retrieved and hashed image bytes; it does not independently establish artwork authenticity or provenance.
- No visual labels, human annotations, quality ratings, or benchmark splits are created.
- Do not train, tune, or report model performance against this small candidate collection as though it were a representative benchmark.
