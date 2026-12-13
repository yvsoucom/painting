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

The research branch contains the PSR 0.1 baseline, two Layer 3 implementations, capability registry, multi-resource coordination, and a bounded notation-engineering cycle for a provisional PSR 0.2 brush-stroke primitive. Hosted Actions run 125 passed 51 tests on Python 3.11 for the PSR 0.2 validator/interpreter. A mixed-primitive misty-landscape score and a dedicated `painting-psr-v0-2` validate/render command have now been added; the existing `painting-psr` PSR 0.1 command remains separate. CI verification of this latest landscape/CLI addition is pending. The brush renderer remains a geometric approximation; visual fidelity against real brushwork is unvalidated. The project is not yet an autonomous painting agent, and no AGI claim is made. See the project plan and experiment records for scope and limitations.
