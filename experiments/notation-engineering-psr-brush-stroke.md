# Constrained Notation Engineering: PSR Brush-Stroke Candidate

**Status:** Candidate proposal and executable example validation implemented. The extension is not part of the active PSR 0.1 specification and is not registered as PSR 0.2.

## Gap being addressed

PSR 0.1 supports `polyline`, `polygon`, `ellipse`, and `rect`. Its style has one `stroke_width` value per operation. It therefore cannot directly express a path whose brush width changes along the path according to pressure.

This is a concrete representation gap for painting: a brush mark is not always a constant-width geometric line.

## Candidate extension

The proposal introduces a provisional PSR 0.2 primitive, `brush_stroke`:

- `geometry.points`: ordered normalized `[x, y]` samples.
- `geometry.pressure`: one normalized pressure sample for each point.
- `style.stroke_width`: base brush width; pressure scales width along the path.
- `style.fill`: must be null.

The proposal limits samples to 2–4096 points and normalized coordinates and pressure values to [0, 1]. The sample operation is in `examples/proposals/brush-stroke-operation.json`; the human-readable candidate contract is `proposals/psr-0.2-brush-stroke/extension.json`.

## Implemented engineering cycle

`ConstrainedNotationEngineer` performs a bounded cycle:

1. Identify a gap from a small, explicit requirement catalogue.
2. Produce a versioned candidate contract for the identified gap.
3. Validate the candidate's identity, base/target notation versions, gap traceability, primitive contract, and executable sample operation.
4. Keep unknown gap types unresolved rather than pretending to solve them.
5. Return `validated_candidate_not_registered`; it does not mutate PSR 0.1 or register PSR 0.2.

This is deliberately a constrained, transparent baseline. The gap detector and proposal strategy are hand-specified for one feature class. It is not evidence of open-ended autonomous notation invention.

## Validation coverage

Tests cover recognized and unknown gaps, malformed requirement input, proposal generation, rejection of unknown proposals, point/pressure cardinality, coordinate and pressure bounds, style constraints, end-to-end candidate status, primitive-contract tampering, and gap-provenance tampering. Hosted GitHub Actions run 108 passed all 43 repository tests on Python 3.11: https://github.com/yvsoucom/painting/actions/runs/49103390301.

## Not yet established

- Compatibility of existing consumers with a full PSR 0.2 document.
- SVG interpretation of variable-pressure brush strokes.
- Visual fidelity against actual Chinese painting brushwork.
- Empirical usefulness compared with a PSR 0.1 encoding.
- Autonomous discovery of gap classes not included in the explicit catalogue.

## Next steps

Implement an isolated PSR 0.2 parser/profile and an SVG brush-stroke interpreter, preserve PSR 0.1 behavior, then compare rendered outputs with reference brush marks and add visual evaluation. Only after those tests should the candidate be considered for notation registration.


## PSR 0.2 interpreter prototype

An isolated `validate_score_v0_2` profile validator and `BrushStrokeSvgInterpreter` have now been added. The validator accepts the provisional `brush_stroke` primitive and reuses the PSR 0.1 structural checks for the legacy subset; the PSR 0.1 validator still rejects version 0.2. The SVG interpreter converts the pressure samples into a variable-width polygon outline and emits a per-operation trace. It is a geometric approximation, not physical brush simulation. New tests cover mixed legacy/brush operations, strict PSR 0.1 compatibility, non-finite pressure rejection, and renderer capability metadata.

The first CI attempt found one incorrect test assertion about the JSON Schema's `allOf` structure; the schema and renderer tests otherwise passed. The assertion was corrected. Hosted GitHub Actions run 125 passed **51 tests** on Python 3.11: https://github.com/yvsoucom/painting/actions/runs/49103741247.
