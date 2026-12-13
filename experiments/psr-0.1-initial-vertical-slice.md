# PSR 0.1 Initial Vertical-Slice Experiment

**Date:** 2026-12-13  
**Status:** Local prototype checks passed; hosted CI not yet verified  
**Implementation:** PSR 0.1 on research/unh-three-layer-foundation

## Question

Can a small machine-readable painting score be validated and interpreted by a deterministic renderer such that changes to the score produce corresponding changes in the output?

## Test setup

- PSR profile: 0.1
- Example: First Misty Landscape
- Canvas: 800 × 600
- Primitive types: polyline, polygon, ellipse, rectangle
- Coordinates: normalized to [0, 1]
- Rendering: deterministic SVG, operation array order preserved
- Runtime: Python 3.11 in a temporary local test workspace
- Source basis: source files fetched from the GitHub research branch; the test workspace used the same implementation and tests, with the example score represented using the same values.

## Results

Nine unit tests passed in the local test run:

1. Example score validates.
2. Renderer emits the expected SVG primitive counts.
3. Operation order is preserved.
4. Changing score geometry changes the generated SVG.
5. Duplicate operation identifiers are rejected.
6. Out-of-bounds coordinates are rejected.
7. A polyline with a fill is rejected.
8. CLI validation command succeeds.
9. CLI rendering command writes an SVG file.

A separate Draft 2020-12 schema check and sample validation were also performed against the authored schema structure.

## Interpretation

The experiment supports a narrow claim: the current score representation is machine-readable, the validator rejects selected malformed instances, and the deterministic interpreter uses score geometry and operation order to produce SVG output.

It does **not** demonstrate:
- correct semantic interpretation of traditional Chinese painting concepts;
- brush, ink, paper, or material simulation;
- aesthetic quality or expert-level painting;
- autonomous notation-system engineering;
- autonomous score authoring;
- generalization to unfamiliar painting tasks;
- AGI.

## CI status

A GitHub Actions workflow was added to run the unit tests on pushes and pull requests. The GitHub integration did not return a workflow run for the commits created in this session, so hosted CI execution remains unverified. The local test result must not be represented as a successful hosted CI run.

## Next experiment

Add semantic constraints and a score-to-render trace, then compare a manually authored score with a score authored by a Layer 1 agent. Evaluate validity, semantic coverage, interpreter correspondence, and task quality separately.
