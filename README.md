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
- [Reference collection manifest](knowledge/reference-set-v0.1.json)
- [Annotation schema](schema/annotation-0.1.schema.json)
- [Human annotation rubric v0.1](experiments/human-annotation-rubric-v0.1.md)
- [Machine-readable rubric](knowledge/annotation-rubric-v0.1.json)
- [Blinded reviewer package protocol](experiments/blinded-review-package-v0.1.md)
- [Reviewer submission analysis protocol](experiments/reviewer-submission-analysis-v0.1.md)
- [Private reviewer submission intake](experiments/private-reviewer-submission-intake-v0.1.md)
- [Reference acquisition script](scripts/acquire_met_references.py)
- [Dialogue record](dialogue/2026-12-13-unh-source-and-project-foundation.md)
- [Append-only action log](logs/actions.jsonl)

## Research integrity

A generated image is not, by itself, evidence of correct notation interpretation or AGI. The project evaluates notation validity, semantic adequacy, interpretation correctness, implementation correctness, task quality, autonomy, and transfer separately. Results and limitations will be reported honestly.

## Development

The main branch is the stable baseline. Active research is on research/unh-three-layer-foundation.

The research branch contains the PSR 0.1 baseline, capability registry, multi-resource coordination, bounded notation engineering, and a provisional PSR 0.2 brush-stroke profile. A 15-operation mixed-primitive landscape score is validated and rendered by the dedicated `painting-psr-v0-2` command; the existing `painting-psr` PSR 0.1 command remains separate. A provenance-first starter set of four Met public-domain landscape records and their image files is now committed with SHA-256 checksums. A strict provenance-separated annotation contract and reproducible Met IIIF acquisition workflow are included. Four blank metadata-only annotation templates and a proposed five-dimension ordinal review rubric are available. A checksum-verifying catalog-blinded reviewer-pack builder and Actions artifact workflow are implemented. Submission validation, ordinal agreement analysis, and private hash-preserving intake are implemented; independent ratings remain pending. Layer 3 now extracts notation-derived structural features (role/primitive counts, coordinate bounds, brush pressure/length statistics, and clearly labelled geometric proxies); these are not pixel-level or aesthetic evaluations. Hosted GitHub Actions run 235 passed all 70 tests on Python 3.11, including verification of the four committed image files against their SHA-256 manifest., including the new structural analyzer and analysis CLI tests. The renderer remains a geometric approximation, not physical brush simulation. The project is not yet an autonomous painting agent, and no AGI claim is made. See the project plan and experiment records for scope and limitations.
