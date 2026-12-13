# PSR 0.2 Mixed-Primitive Misty Landscape Vertical Slice

**Status:** Implemented; hosted CI verified (56 tests, Python 3.11)  
**Date:** 2026-12-13  
**Profile:** Provisional PSR 0.2

## Objective

Exercise the new pressure-sampled `brush_stroke` primitive in a complete composition while retaining PSR 0.1 geometric primitives. Provide a reproducible command-line path that does not alter the PSR 0.1 CLI.

## Score

`examples/first-misty-landscape-v0.2.psr.json` contains 15 ordered operations: geometric mountain regions, sun, water, and foreground rock, plus pressure-varying ridge contours, mist bands, water marks, a tree trunk, branches, and a rock contour. The score uses normalized coordinates and per-point pressure samples.

## Reproduction

Install the project in editable mode, then run:

```bash
python -m pip install -e .
painting-psr-v0-2 validate examples/first-misty-landscape-v0.2.psr.json
painting-psr-v0-2 render examples/first-misty-landscape-v0.2.psr.json --output build/first-misty-landscape-v0.2.svg
```

The renderer is deterministic and emits a per-operation trace through its Python API. The SVG contains polygons for pressure-sampled strokes and retains IDs/roles for inspection.

## Pressure-width behavior check

The reference interpreter computes each sample radius as:

`radius = base_stroke_width × pressure / 2`

A unit test uses a horizontal two-point stroke on a 100 × 100 canvas with base width 20 and pressure samples 0.25 and 0.75. The resulting local full widths are 5 and 15 pixels respectively. This verifies the implemented linear mapping, not a physical brush-pressure law.

## What this demonstrates

- A single PSR 0.2 score can mix legacy geometric operations and the new pressure-sampled brush operation.
- Layer 2 validates the profile before execution.
- Layer 3 interprets all score operations in order and exposes an operation trace.
- The version-specific CLI validates and renders PSR 0.2 without changing the existing PSR 0.1 command.

## What it does not demonstrate

This is not yet a faithful traditional Chinese landscape painting. Pressure changes only the geometric width of a stroke at supplied sample points. The implementation has no bristle dynamics, ink/water interaction, absorption, dry-brush behavior, paper texture, painterly layering model, depth reasoning, or learned style knowledge. The composition is authored by hand, not autonomously discovered by Layer 1. No human visual-quality assessment or reference-image comparison has been conducted. Passing software tests establishes implementation behavior, not aesthetic or semantic quality and not AGI.

## Evaluation plan

The next experiment should establish a reference set with explicit provenance and task annotations; compare rendered output with references using both structural criteria and blinded human review; separately measure score validity, semantic coverage, interpreter correctness, and visual/task quality. Avoid claiming that pixel similarity alone captures Chinese painting quality.
