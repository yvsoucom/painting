# PSR 0.1 — First Executable Vertical Slice

PSR 0.1 is a deliberately restricted experimental notation profile for simple landscape compositions. It is a provisional research artifact, not a validated universal painting language and not a complete model of traditional Chinese painting.

## Files

- `schema/psr-0.1.schema.json`: JSON Schema description of the initial profile.
- `examples/first-misty-landscape.psr.json`: an authored score.
- `src/painting/layer2/`: notation loading and validation.
- `src/painting/layer3/`: deterministic SVG interpreter, capability description, and interpretation trace.
- `src/painting/psr.py`: compatibility facade exposing the public PSR API.
- `tests/test_psr.py` and `tests/test_cli.py`: validator, interpreter, and CLI tests.

## Run

From the repository root:

```bash
python -m unittest discover -s tests -v
```

Install the package in editable mode and use the CLI:

```bash
python -m pip install -e .
painting-psr validate examples/first-misty-landscape.psr.json
painting-psr render examples/first-misty-landscape.psr.json --output first-misty-landscape.svg
```

The fixed-rule Layer 1 baseline can author a score from a high-level task:

```bash
painting-agent run examples/tasks/misty-landscape.task.json \\
  --score-output build/misty-landscape.psr.json \\
  --svg-output build/misty-landscape.svg
```

This is a deterministic baseline, not autonomous notation engineering. It can select between the SVG and scene-graph interpreters by output capability. See [Layer 1 documentation](../src/painting/layer1/README.md) and the [Layer 1 experiment](../experiments/layer1-rule-based-baseline.md).

Alternatively, render the example:

```bash
PYTHONPATH=src python -c "from painting.psr import load_score, render_svg; from pathlib import Path; Path('first-misty-landscape.svg').write_text(render_svg(load_score('examples/first-misty-landscape.psr.json')), encoding='utf-8')"
```

## Semantics and limitations

- Coordinates are normalized to the canvas: (0, 0) is the top-left and (1, 1) the bottom-right.
- Operations are interpreted in array order; later elements are drawn over earlier elements.
- The supported primitives are polyline, polygon, ellipse, and rectangle.
- Roles are semantic labels for evaluation and future specialized interpreters. The current renderer does not infer artistic meaning from them.
- Styles currently express stroke, stroke width, fill, and opacity.
- This interpreter creates vector geometry. It does not simulate brush loading, pressure dynamics, paper absorption, ink diffusion, or historical painting styles.
- A valid score is not necessarily aesthetically good or semantically complete.

Layer 2 validates the score; Layer 3 declares its input/output capability and returns an interpretation trace linking each score operation to a rendered SVG primitive. The trace records execution correspondence, not aesthetic correctness or semantic understanding. The JSON Schema and Python validator express the same intended profile; tests are the executable conformance checks for the Python implementation. Future versions must be versioned rather than silently changing this profile.
