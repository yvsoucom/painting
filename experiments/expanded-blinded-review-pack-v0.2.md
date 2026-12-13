# Historical Record: Expanded Ten-Image Blinded Reviewer Package v0.2

**Status:** Legacy evaluation tooling. Superseded as the primary experimental workflow by [Human-Knowledge-Guided Notation Development and Painting Reconstruction v0.1](human-knowledge-guided-reconstruction-v0.1.md).

## Research direction

The project does **not** require independent blinded reviewers, reviewer questionnaires, completed reviewer JSON files, inter-reviewer agreement, or release of an identity key. The adopted method uses human painting knowledge as an explicit knowledge source, an agent to develop/adapt notation and author notation instances, a Layer 3 interpreter/renderer to simulate the painting, and knowledgeable human comparison to identify discrepancies and provide corrective feedback.

The ten-image collection remains useful as a small reconstruction case set, subject to the provenance and limitations below. The earlier reviewer package is not the active experiment deliverable. Do not wait for reviewer submissions or populate `incoming/reviewer-submissions/` for the current research plan.

## Historical artifact provenance

The v0.2 workflow created a catalog-blinded package for ten Met landscape images in a fixed order:

1. Four checksum-verified v0.1 reference images.
2. Six v0.2 candidates reacquired from the Met object API after confirming object IDs and `isPublicDomain=true`.

The original source manifests remain separate. The ten images are a small convenience sample, not a representative benchmark or a held-out set if used for notation/rendering development.

- Candidate acquisition run 2: https://github.com/yvsoucom/painting/actions/runs/49132131594
- Candidate artifact: https://github.com/yvsoucom/painting/actions/runs/49132131594/artifacts/16683980665
- Expanded reviewer-package workflow run 1: https://github.com/yvsoucom/painting/actions/runs/49134610177
- Historical reviewer ZIP artifact: https://github.com/yvsoucom/painting/actions/runs/49134610177/artifacts/16683809641
- Historical reviewer ZIP SHA-256: `de4a2b5ffa912d9b0ceaf1a13cdaac92e5a7fee9ab2ca630359bb78cd3628dd6`
- Candidate acquisition outer ZIP SHA-256: `7cd34c7e46ad19b11e6000a20f4ffdc3bd4e3831e8d53c1ee3403e9c0cdfc31a`

The coordinator reconstruction script and private identity key were implemented to support the old intake workflow. They are not required for the current reconstruction loop. Retain any locally acquired files only under the applicable source and rights conditions; keep private coordinator material out of Git and do not distribute an identity key.

## Historical implementation and verification

The earlier reviewer package used aliases `painting-001` through `painting-010`, with the alias key kept separate from the reviewer ZIP. Local structural verification later confirmed ten image files, ten template rows, and the expected alias sequence. Hosted CI run 388 passed 97 software tests, including synthetic coordinator reconstruction tests.

These results establish package structure and software behavior only. They do not establish painting reconstruction quality, semantic adequacy, artistic validity, or human ratings. No independent reviewer submissions or ratings were received.

## Current use of the ten images

Use the ten references as cases in the human-knowledge-guided reconstruction protocol. For each case, preserve source/checksum information, the human painting-knowledge inputs, notation-system and notation-instance versions, renderer configuration/output, machine measurements actually implemented, human comparison observations, corrective feedback, and each subsequent iteration. Do not describe this development set as held-out evaluation data.

The old reviewer ZIP, templates, identity key, intake scripts, and agreement scripts may remain in the repository for historical reproducibility. They are optional legacy utilities, not prerequisites or the primary evaluation method.
