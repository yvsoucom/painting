# Painting: UNH Three-Layer AGI Research Project

**Status:** Three-layer prototype and research-data tooling implemented; semantic validation, human evaluation, and open-ended autonomy remain pending  
**Date:** 2026-12-13  
**Primary reference:** Lican Huang, *The Universal Notation Hypothesis: The Road to Artificial General Intelligence*, Revision 12 (2026), LaTeX source supplied by the user.  
**Related implementation:** https://github.com/yvsoucom/Calligraphy

## 1. Research objective

Develop an experimental painting system that investigates UNH through a complete, auditable three-layer implementation. Given a painting objective, the system should progressively research the task, select or engineer a notation system, author a task-specific notation instance, discover and coordinate suitable interpreters and rendering resources, evaluate the result, and adapt from feedback.

This is research toward general intelligent behavior, not a claim that image generation, LLM use, or tool coordination constitutes AGI.

## 2. Three functional layers

### Layer 1 — Intelligence and Notation Development
Formulates goals and constraints; researches the task; discovers and selects capabilities; engineers notation systems (discover, reconstruct, invent, adapt, optimize); authors concrete notation instances; coordinates Layer 3; evaluates evidence; recovers from errors; and revises plans, notation, or implementation choices. It must not be reduced to a fixed workflow executor.

### Layer 2 — Notation
Stores versioned notation systems, specifications, mappings, constraints, and task-specific notation instances. It records syntax, semantics, provenance, assumptions, uncertainty, compatibility, and validation status. Notation-system engineering and instance authoring are Layer 1 functions; Layer 2 is the representational repository and interface.

### Layer 3 — Interpretation and Implementation
Provides parsers, validators, grounding mechanisms, geometry and spatial computation, image processing, compositing, rendering, brush/ink simulation, visual analysis, evaluation, and optional specialized generative models. Implementations must be replaceable and expose capability contracts, traces, assumptions, and limitations.

These are functional boundaries, not necessarily separate processes or machines.

## 3. Initial domain and PSR scope

Start with traditional Chinese landscape painting and a bounded scene, not all painting. Investigate candidate concepts including objects and regions; spatial relations, depth, scale, overlap, and composition; contour, texture, tonal value, ink density, and color; operations such as placement, drawing, washing, layering, softening, and refinement; and brush/material behavior where representable and testable.

Painting Score Representation (PSR) is proposed in UNH Revision 12, not a completed or validated framework. Treat its vocabulary and schema as candidates. Every symbol and semantic rule needs a definition, examples, validation behavior, and provenance. Preserve uncertainty and interpretive ambiguity rather than disguising aesthetic judgments as objective facts.

A notation system is distinct from a notation instance: the system defines reusable rules; an instance is one concrete painting score.

## 4. Development stages

**Implemented baseline (2026-12-13):** The research branch contains PSR 0.1 schema/example/validator, deterministic SVG and scene-graph interpreters, a capability registry, multi-resource coordinator, fixed-rule Layer 1 task-to-score baseline, bounded notation-engineering proposal cycle, and a separate PSR 0.2 brush-stroke validator/interpreter. A 15-operation mixed-primitive misty-landscape score is validated and rendered. The pressure-varying stroke interpreter constructs variable-width polygon outlines; it is a geometric approximation, not physical brush simulation.

The research branch contains four acquired Met public-domain landscape images and a separate acquired manifest with SHA-256 checksums. A separate v0.2 candidate manifest adds six catalogued Chinese landscape works. Hosted acquisition run 2 confirmed public-domain status for all six and verified file integrity and image-space feature extraction; acquired images/manifests are preserved in a time-limited workflow artifact rather than committed binaries. The original curated manifests remain separate. The ten images are a small reconstruction case set for the adopted human-knowledge-guided workflow, not a blinded reviewer panel or representative benchmark. The active experiment records human painting knowledge, agent notation-system engineering and instance authoring, Layer 3 interpretation/rendering, human comparison observations, corrective feedback, and iteration provenance. Earlier blinded-package generation, identity-key reconstruction, reviewer intake, and agreement-analysis tools remain historical/optional utilities; independent reviewer submissions are neither expected nor a prerequisite.

Layer 3 has two distinct analysis paths:
- **Notation-derived structural analysis:** role/primitive counts, coordinate bounds, brush length/pressure statistics, and explicitly uncalibrated geometry proxies.
- **Image-space analysis (new v0.1):** integrity verification of file identity, decoding, dimensions and declared metadata; deterministic grayscale luminance, thresholded dark occupancy, adjacent-pixel edge density, and coarse spatial/tonal grids. These are descriptive pixel statistics, not object recognition, semantic annotation, or aesthetic ratings.

### Stage 0 — Research foundation
Preserve UNH terminology; distinguish source claims from implementation decisions; establish repository architecture, dialogue/action records, decision records, and reproducible experiment conventions.

### Stage 1 — Minimal three-layer vertical slice
Specify a minimal PSR schema; implement parser/validator and deterministic Layer 3 renderer; author one reference score; verify serialization, validation failures, score-to-render correspondence, and deterministic output. This is a baseline, not autonomous notation engineering.

### Stage 2 — Knowledge and grounding

The active workflow now uses a provenance-aware human painting-knowledge resource. `knowledge/painting-knowledge-v0.1.json` is an intentionally empty capture template, not a populated or validated knowledge base; `experiments/painting-knowledge-capture-guide-v0.1.md` defines entry provenance, uncertainty labels, Layer 1 use, and the human comparison/correction loop. Populate entries only from attributable human knowledge or explicitly labeled task instructions. Track each knowledge entry through notation decisions and experiment runs. The recommended sequence starts with cross-style task foundations (composition, spatial relations, elements, overlap, depth cues, tonal relationships, and observable marks), proceeds to material/technique and landscape-element knowledge, then adds style-/school-/period-specific knowledge, and finally records reference-specific observations and corrective feedback. `knowledge/painting-knowledge-taxonomy-v0.1.json` is an organizational scaffold only, not a validated art-historical taxonomy or a source of asserted painting rules.
Build provenance-aware painting knowledge; add visual analysis where available; distinguish sourced observations, inferences, and aesthetic judgments; establish held-out evaluation examples. **Current sub-milestone (verified):** acquired-image integrity checks and descriptive image-space feature extraction are implemented. Hosted GitHub Actions run 282 passed all 86 tests on Python 3.11 and successfully verified and analyzed all four committed reference images. Human annotations and split assignment are not prerequisites for the adopted workflow. The expanded v0.2 candidate manifest and API-checked acquisition workflow are in place; hosted acquisition run 2 succeeded; the artifact and checksums are documented in the v0.2 experiment record.

\n\n**New Layer 1 tool (read-only first slice):** `src/painting/layer1/knowledge_notation.py` maps each provenance-validated knowledge entry to an explicit PSR capability record. It reports `partial`, `unsupported`, or `unmapped`, preserves the entry's provenance, and emits candidate requirements linked to knowledge IDs. Partial means only a low-level representational proxy exists, not full semantic or artistic coverage. Unknown topics remain unmapped. The CLI is `painting-knowledge-notation KNOWLEDGE.json --output REPORT.json`. It leaves both knowledge and PSR unchanged; notation adoption remains subject to explicit human approval. Tests use synthetic fixtures only and do not add invented painting facts to the knowledge base. **Hosted verification complete:** GitHub Actions run 418 passed all 104 tests on Python 3.11, including all seven new tests; reference-image verification and feature analysis also passed. This verifies software behavior only; no populated-knowledge or artistic-quality claim follows.\n\n### Stage 3 — Notation-system engineering
Have Layer 1 identify representational gaps, propose schema/rule changes, examples and migrations, and test expressiveness, consistency, interpretability, composability, and implementation support. Version accepted changes and retain rejected proposals with reasons. Test on tasks not used to design the notation.

### Stage 4 — Autonomous notation-instance authoring
Given an objective, author a score without step-by-step human instructions; check syntax, semantic coverage, constraints, and ambiguity; state what cannot be represented confidently.

### Stage 5 — Capability discovery and coordination
Register Layer 3 implementations through explicit capability contracts; discover/select geometry, rendering, brush simulation, image analysis, and optional generative resources; record mappings and execution traces. Compare deterministic rendering and learned generation without conflating their evidence.

### Stage 6 — Evaluation and adaptive improvement
Evaluate notation validity, semantic adequacy, interpretation correctness, implementation correctness, visual/task quality, reliability, and resource cost separately. Use feedback to revise notation, instances, implementation choices, or plans. Compare with fixed-pipeline and no-notation baselines; prevent evaluation-set leakage.

### Stage 7 — Generality and transfer
Test held-out compositions, unfamiliar object combinations, changed constraints, and new painting sub-tasks. Test whether Layer 1 detects representational inadequacy and develops/adapts notation. Later investigate partial mappings to CWSR/Calligraphy, documenting information loss and non-equivalences. Report autonomy, transfer, robustness, and limitations.

## 5. Evaluation framework

Report separately: notation validity; semantic adequacy; interpretation correctness; implementation correctness; task and visual quality; coordination quality; adaptation; transfer; autonomy; and efficiency/reliability. Use ablations to isolate notation, Layer 1 reasoning, and Layer 3 contributions. Use knowledgeable human comparison as an iterative feedback step: record concrete discrepancies between each original and simulated image, the corrective knowledge supplied, and the subsequent change. This is not an independent blinded-review panel. Aesthetic judgments remain partly subjective; disclose who supplied the knowledge and feedback.

## 6. Autonomy and safety boundaries

The agent may research, propose, implement, test, and revise within the repository workflow. It must not fabricate citations, observations, expert validation, or test results; silently promote unreviewed notation to validated status; overwrite the stable baseline or erase history; execute arbitrary code embedded in untrusted notation; or claim tests passed unless they were actually run and recorded. Prefer deterministic declarative notation operations. External execution and model/tool calls must be explicit, bounded, and logged.

## 7. Dialogue and action recording

- `dialogue/`: dated summaries of user decisions and project discussions available to this workflow.
- `logs/actions.jsonl`: append-only records of research, decisions, code changes, tests, commits, failures, and tool operations.
- `decisions/`: architecture and research decisions with rationale and alternatives.
- `experiments/`: protocols, configurations, raw results, and evaluation reports.
- `knowledge/`: sourced knowledge with citation, provenance, confidence, and review status.

Each action record should include stable action ID, UTC timestamp, actor, action type, objective, inputs/references, changed paths, outcome, evidence, and related commit SHA when known. Never rewrite history; append a correction/superseding event. Repository logs cannot automatically capture every ChatGPT interface message unless an export or integration is implemented.

## 8. Branch and release policy

Keep main as the stable baseline. Work on `research/unh-three-layer-foundation` and subsequent topic branches. Commit changes with corresponding action-log entries. Merge only after review and relevant tests. Tag only reproducible milestones, not unvalidated claims.

## 9. Initial acceptance criteria

The first meaningful milestone requires documented layer interfaces; a versioned, machine-validated PSR; a concrete score interpreted by a deterministic renderer; a test showing the renderer follows score semantics rather than a hard-coded example; reproducible output under a pinned environment; tests for invalid and ambiguous notation; and dialogue, action, provenance, and experiment records.

Autonomous notation development and transfer are later milestones and must be demonstrated separately.

## 10. Reference basis

- Huang, Lican. *The Universal Notation Hypothesis: The Road to Artificial General Intelligence*. Revision 12 (2026), source supplied for this project.
- Huang, Lican. *Shu Dao: A Calligraphy Score Framework Linking Calligraphy, Music, and Performance*. arXiv:2606.00001 (2026). Related code: https://github.com/yvsoucom/Calligraphy

UNH Revision 12 explicitly presents PSR as a proposed research concept, not a completed or validated framework. This project starts from that status.
