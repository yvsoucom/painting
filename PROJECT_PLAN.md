# Painting: UNH Three-Layer AGI Research Project

**Status:** PSR 0.1 baseline, two-resource coordination, and a bounded notation-extension candidate implemented; visual/semantic validation and open-ended autonomy remain pending  
**Date:** 2026-12-13  
**Primary reference:** Lican Huang, The Universal Notation Hypothesis: The Road to Artificial General Intelligence, Revision 12 (2026), LaTeX source supplied by the user.  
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

Start with traditional Chinese landscape painting and a bounded scene, not all painting. Investigate candidate concepts including:
- objects and regions (mountains, water, trees, rocks, dwellings, paths, boats);
- spatial relations, depth, scale, overlap, and composition;
- contour, texture, tonal value, ink density, and color;
- operations such as placement, drawing, washing, layering, softening, and refinement;
- brush and material behavior where representable and testable.

Painting Score Representation (PSR) is proposed in UNH Revision 12, not a completed or validated framework. Treat its vocabulary and schema as candidates. Every symbol and semantic rule needs a definition, examples, validation behavior, and provenance. Preserve uncertainty and interpretive ambiguity rather than disguising aesthetic judgments as objective facts.

A notation system is distinct from a notation instance: the system defines reusable rules; an instance is one concrete painting score.

## 4. Development stages

**Current progress (2026-12-13):** The research branch contains the PSR 0.1 schema/example/validator, deterministic SVG and scene-graph interpreters, a capability registry, multi-resource coordinator, and fixed-rule Layer 1 task-to-score baseline. Hosted GitHub Actions run 91 passed 32 tests. A constrained Layer 1 notation-engineering cycle now identifies one explicit gap (variable-pressure brushwork), proposes a PSR 0.2 `brush_stroke` candidate, and validates its contract and sample operation without registering it. Hosted Actions run 108 passed 43 tests on Python 3.11. This is bounded rule-based proposal/validation, not open-ended autonomous notation invention. A separate PSR 0.2 validator and pressure-varying SVG brush-stroke interpreter now exist; hosted Actions run 168 passed 56 tests on Python 3.11, including the mixed-primitive landscape score, version-specific CLI, quantitative pressure-width scaling, deterministic output, and complete ordered traces. The renderer is a geometric approximation, not physical brush simulation. A 15-operation mixed-primitive misty-landscape score and a dedicated PSR 0.2 CLI have been added. A provenance-first starter set of four The Met public-domain landscape records is catalogued; the four source images have now been downloaded, visually sanity-checked, and committed with SHA-256 checksums; they remain unannotated and unsplit. Layer 3 now has a notation-derived structural analyzer that reports role/primitive counts, coordinate bounds, pressure/length statistics, and uncalibrated geometric proxies. It does not inspect image pixels or measure aesthetics. Hosted GitHub Actions run 235 passed all 70 tests on Python 3.11, including structural analysis, CLI tests, and checksum verification of all four committed reference images. A provenance-separated annotation schema/runtime validator and a safe Met IIIF acquisition script now exist; independent human annotations and split assignment remain pending. Four empty annotation templates and a proposed five-dimension ordinal review rubric are available. A catalog-blinded reviewer-pack builder, separate identity key, and artifact workflow have been added. Submission validation, pairwise ordinal agreement analysis, and private hash-preserving submission intake are implemented; no independent ratings have been collected. The downloader records SHA-256 and file metadata in a separate acquired manifest and never rewrites the curated source manifest. Visual fidelity, semantic adequacy, and AGI hypotheses remain untested.

### Stage 0 — Research foundation
Preserve UNH terminology; distinguish source claims from implementation decisions; establish repository architecture, dialogue/action records, decision records, and reproducible experiment conventions.

### Stage 1 — Minimal three-layer vertical slice
Specify a minimal PSR schema; implement parser/validator and deterministic Layer 3 renderer; author one reference score; verify serialization, validation failures, score-to-render correspondence, and deterministic output. This is a baseline, not autonomous notation engineering.

### Stage 2 — Knowledge and grounding
Build provenance-aware painting knowledge; add visual analysis where available; distinguish sourced observations, inferences, and aesthetic judgments; establish held-out evaluation examples.

### Stage 3 — Notation-system engineering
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

Report separately:
1. Notation validity (grammar/schema and constraints).
2. Semantic adequacy (task-relevant content and relationships).
3. Interpretation correctness (whether interpreter operations correspond to the score).
4. Implementation correctness (whether execution follows interpretation).
5. Task and visual quality (human assessment and suitable objective measures).
6. Coordination quality (capability selection, integration, conflict handling).
7. Adaptation (measurable improvement after feedback).
8. Transfer (held-out/unfamiliar tasks).
9. Autonomy (agent decisions versus human-supplied decisions or fixed workflows).
10. Efficiency and reliability (time, compute, failures, reproducibility, recovery).

Use ablations to isolate notation, Layer 1 reasoning, and Layer 3 contributions. Use blinded human review where feasible. Aesthetic quality is partly subjective; disclose evaluator limitations.

## 6. Autonomy and safety boundaries

The agent may research, propose, implement, test, and revise within the repository workflow. It must not fabricate citations, observations, expert validation, or test results; silently promote unreviewed notation to validated status; overwrite the stable baseline or erase history; execute arbitrary code embedded in untrusted notation; or claim tests passed unless they were actually run and recorded. Prefer deterministic declarative notation operations. External execution and model/tool calls must be explicit, bounded, and logged.

## 7. Dialogue and action recording

- dialogue/: dated summaries of user decisions and project discussions available to this workflow.
- logs/actions.jsonl: append-only records of research, decisions, code changes, tests, commits, failures, and tool operations.
- decisions/: architecture and research decisions with rationale and alternatives.
- experiments/: protocols, configurations, raw results, and evaluation reports.
- knowledge/: sourced knowledge with citation, provenance, confidence, and review status.

Each action record should include stable action ID, UTC timestamp, actor, action type, objective, inputs/references, changed paths, outcome, evidence, and related commit SHA when known. Never rewrite history; append a correction/superseding event.

Conversation capture limitation: repository logs can record only instructions and assistant actions actually available to this workflow. They cannot automatically capture every ChatGPT interface message unless an export or integration is implemented. Do not describe project records as a complete platform transcript.

## 8. Branch and release policy

Keep main as the stable baseline. Work on research/unh-three-layer-foundation and subsequent topic branches. Commit changes with corresponding action-log entries. Merge only after review and relevant tests. Tag only reproducible milestones, not unvalidated claims.

## 9. Initial acceptance criteria

The first meaningful milestone requires documented layer interfaces; a versioned, machine-validated PSR; a concrete score interpreted by a deterministic renderer; a test showing the renderer follows score semantics rather than a hard-coded example; reproducible output under a pinned environment; tests for invalid and ambiguous notation; and dialogue, action, provenance, and experiment records.

Autonomous notation development and transfer are later milestones and must be demonstrated separately.

## 10. Reference basis

- Huang, Lican. The Universal Notation Hypothesis: The Road to Artificial General Intelligence. Revision 12 (2026), source supplied for this project. Relevant topics: three-layer architecture; Agentic Notation Engineering; formal framework; Worked Example II: Painting Notation System Development; staged development; hypotheses H1–H6; limitations and evaluation of generality.
- Huang, Lican. Shu Dao: A Calligraphy Score Framework Linking Calligraphy, Music, and Performance. arXiv:2606.00001 (2026). Related code: https://github.com/yvsoucom/Calligraphy

UNH Revision 12 explicitly presents PSR as a proposed research concept, not a completed or validated framework. This project starts from that status.
