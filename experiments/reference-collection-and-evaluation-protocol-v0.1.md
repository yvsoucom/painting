# Reference Collection and Evaluation Protocol v0.1

**Status:** Starter references curated; annotation and evaluation not yet performed  
**Date:** 2026-12-13

## Reference collection

The starter set is recorded in `knowledge/reference-set-v0.1.json`. It contains four The Metropolitan Museum of Art object records. Each object page marks the image Public Domain; The Met states that Open Access data and public-domain images are available for unrestricted commercial and noncommercial use without permission or fee.

The curated source manifest records object metadata and direct IIIF image URIs. The separate acquired manifest records the committed JPEG paths, byte sizes, media types, and SHA-256 hashes. All four images are now stored under `data/reference_images/`; items remain `metadata_only`, with `evaluation_split=unassigned`. This is not yet a benchmark or representative sample.

## Provenance discipline

Keep separate: (1) institutional metadata, (2) curatorial interpretation attributed to the institution, (3) direct visual annotation by named human annotators, and (4) model inference with algorithm/version/confidence. Preserve uncertain or unidentified attributions exactly as the source states them.

## Evaluation split

Do not assign development/validation/test membership yet. Acquire and inspect images first, assess variation, then create a versioned split with at least one held-out work. Do not use held-out annotations for notation design or parameter tuning.

## Human annotation dimensions

Record observable evidence separately for composition/spatial organization; foreground/middle-ground/background cues; visible motifs; contour and brush-mark characteristics; ink tonal range, washes and texture; negative space and mist; overlap, scale cues and balance. Include region coordinates, annotator ID, rubric version, confidence, and rationale. Do not force every work into every category.

## Quality assessment

Use the proposed five-dimension ordinal instrument in experiments/human-annotation-rubric-v0.1.md and knowledge/annotation-rubric-v0.1.json: composition coherence, spatial legibility, brush-mark articulation, tonal/wash organization, and negative-space integration. Each dimension has explicit 1–5 anchors. Use at least two independent reviewers in the pilot, retain independent ratings, and report disagreement and missingness. Do not force a rating when a dimension is not assessable. The rubric is not yet expert-validated, and no ratings have been assigned. Pixel metrics alone do not measure Chinese painting quality.

## Current machine-analysis boundary

The Layer 3 structural analyzer reports notation-derived features only: operation/role/primitive counts, per-role coordinate bounds, brush centerline length, pressure statistics, and explicitly uncalibrated geometric area proxies. It does not inspect pixels or infer aesthetics, depth, historical style, or semantic correctness.

The executable acquisition and annotation contract is documented in experiments/reference-acquisition-and-annotation-schema-v0.1.md. The curated source manifest is immutable input to the downloader; a separate acquired manifest stores local paths and SHA-256 checksums. The annotation schema and runtime validator keep curatorial interpretations, human observations, and model inferences separate. The four image downloads and checksum verification are complete; human annotations and split assignment remain pending.

## Next acceptance criteria

- Acquire and checksum the four image files without altering rights metadata.
- Add human-reviewed annotations with provenance and confidence.
- Establish an explicit held-out split.
- Implement image-space feature extraction after the annotation protocol is stable.
- Compare score-derived predictions with human annotations and report errors.
