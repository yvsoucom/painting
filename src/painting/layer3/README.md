# Layer 3 — Interpreter Capability Contracts

Layer 3 exposes specialized implementations through a small capability contract. Current interpreters accept PSR 0.1 but provide different outputs:

| Capability | Output | Purpose |
|---|---|---|
| `painting.svg.reference` | `image/svg+xml` | Deterministic geometric rendering |
| `painting.scene_graph.reference` | `application/json` | Structured scene-graph projection |

Each interpreter describes:
- stable capability identifier and version;
- accepted notation and versions;
- output media type;
- determinism;
- supported geometric primitives;
- known limitations.

Layer 1 selects an implementation by matching the requested output format to the capability contract. The same authored PSR score can therefore be interpreted by either implementation without changing the notation instance.

## Important limitations

The scene-graph interpreter preserves the score's objects, roles, geometry, styles, and order. It does not infer new semantic relationships or render pixels. The SVG interpreter renders geometry but does not simulate brushwork or evaluate aesthetics.

This is an initial H3 interface experiment, not a demonstration of broad specialist coordination. Only two simple implementations are registered, and both support the same narrow PSR 0.1 profile.
