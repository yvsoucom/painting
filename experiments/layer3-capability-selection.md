# Layer 3 Capability Selection Experiment

**Date:** 2026-12-13  
**Status:** Prototype and local tests passed; hosted CI unverified

## Question

Can Layer 1 select between distinct Layer 3 implementations by matching a task's requested output to declared implementation capabilities, while keeping the PSR notation instance unchanged?

## Implementations

1. `painting.svg.reference`: accepts PSR 0.1 and emits deterministic SVG.
2. `painting.scene_graph.reference`: accepts PSR 0.1 and emits a structured JSON scene graph.

Both declare their input notation/version, output media type, determinism, supported primitives, and limitations. Layer 1 maps `svg` to `image/svg+xml` and `scene_graph_json` to `application/json`, then selects the first compatible implementation.

## Results

The local suite passed 21 tests. New coverage verifies:
- scene-graph projection preserves score operation order and semantic role labels;
- the same task can request scene-graph JSON and cause Layer 1 to select the scene-graph implementation;
- the selected output is valid JSON and contains the same number of objects as the authored score;
- the Layer 1 CLI can write both SVG and scene-graph JSON outputs.

## Interpretation

This is limited evidence for the implementation-selection component of H3. The notation instance remains unchanged while the selected Layer 3 resource changes according to its declared output capability.

It does not yet demonstrate:
- coordination of multiple specialized resources within one task;
- discovery of unknown capabilities;
- creation or adaptation of implementations;
- semantic translation between independent notation systems;
- autonomous notation-system engineering;
- the matched controlled comparisons required by H7.

The scene-graph interpreter is a deterministic projection, not a perceptual model or independent source of painting knowledge.

## Next step

Add a capability registry and a multi-stage plan that can route different score components to specialized implementations, then merge their outputs with explicit provenance and conflict handling. Keep a fixed-rule routing baseline before testing an adaptive Layer 1 controller.
