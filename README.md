# Painting — UNH Three-Layer Research

This repository investigates the Universal Notation Hypothesis (UNH) through an experimental painting system.

The research architecture has three functional layers:

1. **Layer 1 — Intelligence and Notation Development:** task formulation, learning, notation-system engineering, notation-instance authoring, coordination, evaluation, and adaptation.
2. **Layer 2 — Notation:** versioned painting notation systems, specifications, mappings, and task-specific scores.
3. **Layer 3 — Interpretation and Implementation:** parsers, validators, grounding, geometry, rendering, brush/material simulation, visual analysis, and specialized tools.

The initial domain is a bounded traditional Chinese landscape-painting task. Painting Score Representation (PSR) is a proposed starting point from UNH Revision 12; it is not yet a validated notation framework.

## Project documents

- [Project plan](PROJECT_PLAN.md)
- [Reference acquisition and annotation contract](experiments/reference-acquisition-and-annotation-schema-v0.1.md)
- [Reference collection manifest v0.1](knowledge/reference-set-v0.1.json)
- [Expanded Met candidate manifest v0.2](knowledge/reference-candidates-met-v0.2.json)
- [Expanded candidate acquisition protocol](experiments/expanded-met-reference-candidates-v0.2.md)
- [Annotation schema](schema/annotation-0.1.schema.json)
- [Human annotation rubric v0.1](experiments/human-annotation-rubric-v0.1.md)
- [Machine-readable rubric](knowledge/annotation-rubric-v0.1.json)
- [Blinded reviewer package protocol](experiments/blinded-review-package-v0.1.md)
- [Expanded ten-image blinded review package v0.2 and coordinator reconstruction](experiments/expanded-blinded-review-pack-v0.2.md)
- [Coordinator reconstruction script](scripts/reconstruct_review_pool_v0_2.py)
- [Reviewer submission analysis protocol](experiments/reviewer-submission-analysis-v0.1.md)
- [Private reviewer submission intake](experiments/private-reviewer-submission-intake-v0.1.md)
- [Reference image integrity and feature protocol](experiments/reference-image-integrity-and-features-v0.1.md)
- [Reference acquisition script](scripts/acquire_met_references.py)
- [Dialogue record](dialogue/2026-12-13-unh-source-and-project-foundation.md)
- [Append-only action log](logs/actions.jsonl)

## Research integrity

A generated image is not, by itself, evidence of correct notation interpretation or AGI. The project evaluates notation validity, semantic adequacy, interpretation correctness, implementation correctness, task quality, autonomy, and transfer separately. Results and limitations will be reported honestly.

## Development

The main branch is the stable baseline. Active research is on `research/unh-three-layer-foundation`.

The research branch contains a PSR 0.1 baseline, capability registry, multi-resource coordination, bounded notation engineering, and a provisional PSR 0.2 brush-stroke profile. A 15-operation mixed-primitive landscape score is validated and rendered by the dedicated `painting-psr-v0-2` command; the existing `painting-psr` PSR 0.1 command remains separate.

A provenance-first starter set of four Met public-domain landscape records and their image files is committed with SHA-256 checksums. A separate v0.2 candidate manifest adds six catalogued Chinese landscape records. Hosted acquisition run 2 resolved each primary image through the Met object API after `isPublicDomain=true`, verified all six images (SHA-256, size, media type, decoding and dimensions), extracted pixel features, and uploaded a 30-day artifact. The curated source manifest remains separate from the acquired-image manifest. A new workflow successfully generated a ten-image catalog-blinded review pack from the four v0.1 references and six v0.2 candidates (Actions run 1; artifact SHA-256 recorded in the v0.2 protocol); it keeps the identity key separate and checks exact package coverage. Reviewer intake accepts a manifest-defined image set. Provenance-separated annotation templates, a proposed five-dimension ordinal rubric, reviewer-submission validation/agreement analysis, and private hash-preserving intake are implemented. No independent reviewer submissions or human ratings have been received; all four references remain `metadata_only` and `evaluation_split=unassigned`.

Hosted GitHub Actions run 282 passed all 86 unit tests on Python 3.11 and successfully verified all four acquired reference images (including dimensions and SHA-256) and generated their image-space feature report. Layer 3 includes notation-derived structural analysis and reference-image integrity verification plus descriptive pixel features (luminance, thresholded dark occupancy, edge density, and coarse spatial/tonal grids). These measurements are not semantic labels, human observations, or aesthetic scores. The renderer remains a geometric approximation, not physical brush simulation. The project is not yet an autonomous painting agent, and no AGI claim is made. See the project plan and experiment records for scope and limitations.
