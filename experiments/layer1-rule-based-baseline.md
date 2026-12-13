# Layer 1 Rule-Based Landscape Baseline

**Date:** 2026-12-13  
**Status:** Prototype implemented; local tests passed; hosted CI unverified

## Objective

Test a first Layer 1 to Layer 2 to Layer 3 path: accept a high-level landscape task, analyze its declared elements, author a PSR instance, select a compatible interpreter through its capability description, and execute the score with a trace.

## Method

The baseline accepts Painting Task 0.1 with a canvas, a layout identifier, and a list of scene elements. It supports exactly four elements: mountain, water, tree, and sun. It supports one fixed layout: mountains over water. The authoring rules create five geometric operations for the supplied example.

The agent checks the interpreter's declared notation and version support before selecting it. The resulting run includes task analysis, notation choice, authored score, interpreter output, trace, and a compact decision record. PSR 0.1 includes an explicit sun role so the authored score preserves this basic scene concept.

Unknown elements produce explicit extension proposals marked `proposed_not_validated`. The agent does not automatically approve or implement a notation extension.

## Results

The local test run passed 18 tests across score validation, SVG interpretation, layer boundaries, CLI behavior, and Layer 1 baseline behavior. The Layer 1 tests verify:
- a high-level task produces a valid PSR score and rendered output;
- identical tasks produce identical scores and SVG;
- unsupported elements produce an explicit notation-gap proposal;
- the agent CLI writes both the score and SVG.

The project metadata TOML was parsed successfully and both console entry points were confirmed in the parsed configuration.

## Interpretation against UNH hypotheses

- **H1:** not demonstrated. The agent detects a representational gap and proposes an extension, but does not develop, validate, or register a new notation system.
- **H2:** limited baseline evidence only. It authors a valid instance for one fixed, known task family; it does not yet establish general task-specific authoring.
- **H3:** limited baseline evidence only. It selects a compatible interpreter by capability metadata, but only one implementation is currently registered.
- **H4:** not tested.
- **H5:** not tested; no feedback-driven adaptation loop exists.
- **H6:** not tested; no held-out unfamiliar task evaluation exists.
- **H7:** not tested; matched comparisons and ablations have not been run.

The baseline is intentionally deterministic and rule-based. Its fixed composition template is a control condition, not evidence of general intelligence.

## Next experiment

Introduce a second Layer 3 implementation with a distinct capability profile, then test whether Layer 1 selects between implementations based on score requirements. After that, introduce a constrained notation-engineering cycle in which the agent proposes a PSR extension, validates it against held-out examples, and records approval status without silently promoting proposals.
