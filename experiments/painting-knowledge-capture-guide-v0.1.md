# Painting Knowledge Capture Guide v0.1

**Status:** Active working guide. This document defines how human painting knowledge enters the UNH three-layer experiment; it does not assert that the repository already contains a complete or expert-validated painting knowledge base.

## 1. Purpose

Capture explicit, attributable knowledge that Layer 1 can use to develop or adapt the painting notation system and author painting-specific notation instances. Knowledge is an input to reasoning, not a substitute for reasoning or a pre-approved notation specification.

## 2. Recommended development order

Begin with general cross-style foundations needed to describe a landscape image: composition and spatial relationships, visual elements and part-whole relations, overlap, scale/depth cues, tonal relationships, and observable mark/stroke attributes. Next capture material and technique knowledge, then knowledge about individual landscape elements. Only after this baseline should the project add style-, school-, period-, or artist-specific knowledge. Finally, record observations about each reference image and human comparison feedback. This sequence is a practical engineering choice: it avoids prematurely hard-coding one style into the initial notation. It does not imply that all Chinese painting traditions share one rule set.

The machine-readable topic scaffold is `knowledge/painting-knowledge-taxonomy-v0.1.json`. Its categories are prompts for knowledge capture, not validated art-historical propositions.

## 3. What to capture

Capture knowledge in small, independently traceable entries, for example:

- composition and spatial organization;
- landscape elements and their visual relationships;
- brush types, stroke direction, pressure, rhythm, and layering;
- texture and mark-making conventions;
- depiction of mountains, water, trees, rocks, clouds, and buildings;
- ordering or overlap constraints;
- stylistic or school-specific conventions;
- task-specific instructions for a particular reference image.

These are topic categories, not claims that any particular rule is universally true. Qualify statements by style, period, medium, source, and context.

## 4. Required provenance

Each entry in `knowledge/painting-knowledge-v0.1.json` must identify:

- a stable knowledge ID and topic;
- the exact statement, preferably one claim per entry;
- knowledge type: established principle, technique description, human task instruction, task-specific observation, inference, or uncertain hypothesis;
- source and human provider (or an explicit statement that it is an unsourced instruction);
- date recorded and applicable scope;
- confidence and known limitations;
- intended use in notation development or notation-instance authoring.

Do not silently upgrade an inference or personal preference into established art-historical fact. Where sources or practitioners disagree, preserve the alternatives and context.

## 5. Agent workflow

For each task, Layer 1 should:

1. identify the task requirements and relevant knowledge-entry IDs;
2. distinguish directly supplied instructions from its own inferences;
3. identify representational gaps in the current notation;
4. propose a notation change only when the gap requires one, otherwise author an instance using existing notation;
5. validate the proposed notation and instance;
6. explain the mapping from knowledge entries to notation decisions;
7. pass the validated instance to Layer 3 and retain execution provenance.

A notation rule derived from knowledge must cite the supporting knowledge IDs and record whether the rule is proposed, tested, accepted, or rejected.

## 6. Human comparison and feedback

After rendering, a knowledgeable human compares the original and simulated images and records concrete observations, not an unexplained score. Each observation should identify the image/run, visible region or element, discrepancy or correspondence, suggested correction, and whether the suggestion is a fact, preference, or hypothesis.

Layer 1 should classify the correction target:

- notation system / schema;
- painting-specific notation instance;
- Layer 3 interpreter or renderer;
- capability selection or configuration;
- task plan or knowledge base.

Preserve the original observation and the agent's response. Record accepted and rejected corrections with reasons, then rerun the affected stages.

## 7. Evidence and limits

Keep human-supplied knowledge, agent-generated reasoning, notation artifacts, renderer behavior, machine-computed metrics, and human comparison observations separate in the experiment record. Do not claim autonomous discovery of knowledge supplied by a person. Do not treat pixel similarity as semantic or aesthetic truth. The ten current images are development cases and must not be called a held-out benchmark if they influence design or correction.

## 8. Machine-readable template

Add entries to `knowledge/painting-knowledge-v0.1.json`. Keep the top-level contract and provenance fields intact. Never invent sources, provider identities, confidence values, or validation outcomes.
