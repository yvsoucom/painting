# Human-Knowledge-Guided Notation Development and Painting Reconstruction v0.1

**Status:** Adopted experimental direction for the Painting — UNH three-layer research. This protocol supersedes independent blinded reviewer submission as the primary evaluation workflow.

## 1. Research objective

Investigate whether an agent operating through the UNH three-layer architecture can use explicit human painting knowledge to develop or adapt a notation system, author a notation instance for a painting, execute that notation through an interpretation/implementation layer, and improve the reconstruction through comparison with the original.

The experiment is not a panel study and does not require independent reviewers, blinded ratings, reviewer JSON submissions, inter-reviewer agreement, or an identity-key release procedure.

## 2. Three-layer workflow

1. **Human painting knowledge (knowledge source):** Supply documented domain knowledge such as composition, landscape elements, brushwork, stroke direction, texture conventions, spatial relationships, and relevant painting techniques. Record source, author/provider, date, scope, and whether each item is established knowledge, a task-specific instruction, an inference, or an uncertain hypothesis.
2. **Layer 1 — Intelligence and notation development:** Given the task and knowledge base, identify representational requirements and gaps; propose or adapt notation rules and schema; validate the notation design; and author a task-specific notation instance. Record which decisions were agent-generated and which were directly specified by a human.
3. **Layer 2 — Notation:** Store versioned notation specifications, mappings, constraints, and the painting-specific notation instance. The instance must be machine-readable, traceable to its notation version, and validated before execution.
4. **Layer 3 — Interpretation and implementation:** Parse and validate the instance, map notation operations to registered capabilities, and render/simulate the painting. Record implementation versions, parameters, warnings, and output hashes.
5. **Human comparison and corrective feedback:** A knowledgeable human compares the original reference with the simulated image, identifies concrete discrepancies, and supplies corrective knowledge or constraints. This is an iterative development feedback loop, not an independent blind rating exercise.
6. **Adaptation and rerun:** Layer 1 determines whether a discrepancy requires a notation-system change, a notation-instance change, an implementation/capability change, or a revised plan. Version each change and rerun the affected validation and rendering steps.

## 3. Human role and agent role

Humans provide painting knowledge, task context, comparison observations, and corrective feedback. The agent is responsible for reasoning over that knowledge, proposing/engineering the notation system, authoring notation instances within the declared scope, coordinating interpretation capabilities, and recording the resulting execution trace.

Human knowledge provision must not be misreported as autonomous discovery. Likewise, human comparison does not constitute independent expert validation unless a separately designed expert-validation study is actually conducted.

## 4. Per-painting experiment record

For every run, preserve:

- reference image ID, source, rights/provenance, file checksum, and dimensions;
- task statement and the exact human-knowledge inputs, with provenance;
- notation-system name/version and a change history;
- notation-instance file, schema-validation result, and content checksum;
- selected Layer 3 capabilities, implementation versions, configuration, and execution trace;
- generated image path, dimensions, and checksum;
- machine-computed image/structural measurements that are actually implemented, with metric definitions and limitations;
- human comparison observations describing specific visible mismatches or correspondences;
- corrective feedback, the layer it targets, the agent's proposed response, accepted/rejected rationale, and subsequent run identifier;
- reproducibility result and unresolved limitations.

Do not fabricate observations, measurements, or acceptance results. Keep original reference files unchanged. Preserve every iteration rather than overwriting prior scores or outputs.

## 5. Evaluation questions

Evaluate separately:

- **Knowledge grounding:** Are domain-knowledge entries traceable and represented with appropriate uncertainty?
- **Notation-system adequacy:** Can the notation express the required painting structures and operations without ambiguity?
- **Notation-instance adequacy:** Does the authored instance cover the intended elements and relationships?
- **Interpretation correctness:** Does the interpreter implement the declared notation semantics?
- **Reconstruction characteristics:** What structural and image-space differences are measurable between reference and output?
- **Human comparison:** What concrete discrepancies does the knowledgeable human identify, and are they reduced after a documented correction?
- **Adaptation:** Does the agent select an appropriate layer for each correction and preserve backward compatibility or document breaking changes?
- **Reproducibility:** Can the same versioned inputs and environment reproduce the same output or explain any nondeterminism?

Pixel-level metrics are descriptive and can be misleading for stylistic paintings. They must not be treated as semantic understanding or aesthetic quality scores. Human comparison observations should be recorded as evidence tied to a particular image pair and iteration, not converted into fabricated numerical ratings.

## 6. Ten-image reference collection

The existing ten-image collection may be used as a small development and reconstruction case set, subject to its documented provenance and acquisition constraints. It is not a representative benchmark and must not be described as held-out evaluation data if its images or feedback are used to design or tune the notation or renderer. Keep the original four-image baseline and six-image candidate provenance distinct.

For a generalization claim, establish a separate held-out set before tuning against it, with a documented split and no feedback leakage. The current ten-image package's catalog-blinded reviewer format is not required for this workflow.

## 7. Legacy reviewer artifacts

The blinded reviewer ZIP, identity key, reviewer templates, reviewer intake scripts, and inter-reviewer agreement scripts were created for an earlier evaluation design. They are retained as historical/optional tooling and are not part of the adopted primary workflow. Do not recruit reviewers or solicit reviewer JSON files for this experiment unless the research protocol is explicitly changed later. Do not treat an empty incoming reviewer directory as a missing prerequisite.

## 8. Reporting boundary

Report this as **human-knowledge-guided notation development and iterative reconstruction evaluation**. Do not call it fully autonomous painting, autonomous discovery of all painting knowledge, independent human validation, or AGI. State exactly which knowledge and corrections were supplied by humans, which notation decisions were made by the agent, and which operations were performed by the renderer.
