# Painting — UNH Three-Layer Research

This repository investigates the Universal Notation Hypothesis (UNH) through an experimental painting system.

The research architecture has three functional layers:

1. **Layer 1 — Intelligence and Notation Development:** task formulation, learning, notation-system engineering, notation-instance authoring, coordination, evaluation, and adaptation.
2. **Layer 2 — Notation:** versioned painting notation systems, specifications, mappings, and task-specific scores.
3. **Layer 3 — Interpretation and Implementation:** parsers, validators, grounding, geometry, rendering, brush/material simulation, visual analysis, and specialized tools.

The initial domain is a bounded traditional Chinese landscape-painting task. Painting Score Representation (PSR) is a proposed starting point from UNH Revision 12; it is not yet a validated notation framework.

## Project documents

- [Project plan](PROJECT_PLAN.md)
- [Dialogue record](dialogue/2026-12-13-unh-source-and-project-foundation.md)
- [Append-only action log](logs/actions.jsonl)

## Research integrity

A generated image is not, by itself, evidence of correct notation interpretation or AGI. The project evaluates notation validity, semantic adequacy, interpretation correctness, implementation correctness, task quality, autonomy, and transfer separately. Results and limitations will be reported honestly.

## Development

The main branch is the stable baseline. Active research is on research/unh-three-layer-foundation.

The first PSR 0.1 vertical slice is now present on the research branch: a provisional JSON Schema, an example landscape score, a dependency-free validator, a deterministic SVG interpreter, a CLI, and unit tests. The prior baseline passed 21 local tests. A capability registry and multi-resource coordination path have now been added, with 12 additional tests committed; the expanded suite now passes 32 tests in hosted GitHub Actions (run 91). The project is not yet an autonomous painting agent, and no AGI claim is made. See the project plan and experiment record for exact scope and limitations.
