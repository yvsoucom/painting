# Layer 1 — Rule-Based Landscape Baseline

This module is the first executable Layer 1 baseline. It accepts a high-level task specification, checks whether the task falls within its fixed supported subset, authors a PSR 0.1 instance, selects a compatible registered interpreter based on requested output media type, and returns the score, interpretation, execution trace, and a decision record.

## Run

```bash
python -m pip install -e .
painting-agent run examples/tasks/misty-landscape.task.json \
  --score-output build/misty-landscape.psr.json \
  --svg-output build/misty-landscape.svg
```

## Current scope

Supported elements: mountain, water, tree, and sun. Supported composition: mountains over water. Supported output formats: SVG and structured scene-graph JSON. The layout and geometry are fixed rules.

If an element is unsupported, the agent returns a proposed notation/composition gap with status `proposed_not_validated`. It does not silently modify the PSR schema or claim that it has engineered a new notation system.

## Research classification

This is a transparent deterministic baseline for task-to-score authoring and capability-contract selection. It is useful for testing the interfaces and as a control condition for future agent experiments. It does not demonstrate autonomous notation-system engineering (H1), cross-domain coordination (H4), adaptive improvement (H5), general transfer (H6), or the full controlled comparison required by H7.
