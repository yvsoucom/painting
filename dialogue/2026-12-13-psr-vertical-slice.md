# Project Dialogue Record

## 2026-12-13 — PSR 0.1 first executable vertical slice

Following the user's instruction to continue autonomously, the project moved from planning to a minimal executable implementation.

Implemented on research/unh-three-layer-foundation:
- PSR 0.1 JSON Schema for a deliberately restricted landscape score.
- First Misty Landscape example score.
- Python validator with checks for profile version, canvas dimensions, unique IDs, roles, primitive geometry, normalized bounds, styles, and polyline fill restrictions.
- Deterministic SVG interpreter; operations are rendered in score order.
- Command-line interface for validating scores and rendering SVG.
- Unit tests and a GitHub Actions workflow.

The first profile uses semantic role labels, normalized geometry, four SVG primitives, simple stroke/fill/opacity styling, and explicit operation order. It is a minimal experimental representation, not a complete painting language. The current renderer does not infer semantic meaning from role labels or simulate traditional brushwork, ink diffusion, paper, or historical styles.

Local test execution against the fetched source snapshot passed 9 tests. The GitHub Actions workflow was created, but no hosted workflow run was returned by the integration; hosted CI therefore remains unverified.

The initial PSR schema was hardened so polygon point counts, primitive-specific geometry, and the no-fill rule for polylines are reflected in its conditional constraints. The Python validator was also hardened against malformed non-string role and primitive values.

Research decision: retain this minimal score-to-render baseline and do not introduce an LLM/image-generation dependency yet. First establish traceable semantics and reproducible interpreter behavior. The next milestone is to add interpretation traces and stronger semantic constraints, then introduce a Layer 1 agent that authors scores against the same validator and renderer.

No claim of autonomous notation engineering, expert painting quality, or AGI is made.


## 2026-12-13 — Layer 1 task-to-score baseline

Added a transparent fixed-rule Layer 1 agent and task schema. The agent accepts a high-level scene request with a canvas, layout, and element list; checks its supported subset; authors a PSR 0.1 instance; selects a compatible Layer 3 interpreter through its declared capability contract; and returns a score, SVG output, interpretation trace, and decision record.

The baseline currently supports mountain, water, tree, and sun in one mountains-over-water layout. Unsupported elements result in explicit notation-gap proposals marked proposed_not_validated. The system does not yet create or validate new notation rules.

Added a command-line entry point and tests for score authoring, deterministic repeatability, unsupported-element proposals, and CLI output. The local test run passed 18 tests across the complete suite. Project TOML parsed successfully with both CLI entry points registered. Hosted CI remains unverified.

Research interpretation: this is a fixed-rule control baseline and a limited demonstration of task-to-instance authoring and capability-contract selection. It is not evidence of H1 autonomous notation engineering, H4 cross-domain coordination, H5 adaptive improvement, H6 autonomous transfer, or H7's controlled specialization benefit.


## 2026-12-13 — PSR sun role and validation update

Added an explicit sun semantic role to the provisional PSR 0.1 role vocabulary, its JSON Schema, the example score, and the Layer 1 authored instance. This avoids reducing a basic scene object to the generic other role. The profile remains provisional and may evolve before a stable release.

The complete local test run now passes 18 tests, including Layer 1 score authoring, deterministic repeatability, unsupported-element gap proposals, Layer 1 CLI output, and all prior Layer 2/Layer 3 tests. The pyproject.toml metadata was parsed successfully after correcting the console-script table placement.

The Layer 1 implementation remains a fixed-rule baseline. It does not autonomously invent or validate notation-system changes; unsupported concepts are only proposed for later engineering and evaluation.


## 2026-12-13 — Second Layer 3 capability and H3 selection test

Added a second Layer 3 implementation, a deterministic scene-graph JSON interpreter, alongside the SVG renderer. Both consume PSR 0.1 but declare different output media types. Layer 1 now selects the interpreter by matching the task's requested output format to the capability contract. The same score can be rendered to SVG or projected to structured scene-graph JSON.

Added task schema support for output_format, CLI output-path flexibility, scene-graph tests, and Layer 1 selection tests. The local test suite passed 21 tests. This is limited evidence for H3's implementation-selection component only. It does not demonstrate multi-resource coordination, capability discovery, cross-domain mappings, autonomous notation engineering, or H7's controlled specialization benefit.


## 2026-12-13 — Capability registry and multi-resource coordination

The user approved continued autonomous development and explicitly requested that this discussion be saved. The work remains isolated on `research/unh-three-layer-foundation`; `main` remains the original stable baseline.

Added a Layer 3 capability registry that validates required contract fields, rejects duplicate capability IDs, and selects implementations by notation/version, output media type, and primitive coverage. Added a multi-resource coordinator that sends one validated PSR score to multiple selected implementations and records each output, trace, capability ID/version, and failure independently. Aggregate execution reports completed, partial, or failed without discarding successful sibling results.

Added a Layer 1 multi-output path: `run_multi_output` authors one PSR score and requests both SVG and scene-graph JSON by default. The notation instance is shared unchanged across the two implementations. Added 12 tests covering registry behavior, including notation-version mismatch, compatibility, dual-resource execution, missing resources, partial failure, and Layer 1 multi-output planning.

Important verification boundary: the earlier baseline had 21 locally passing tests. The 11 new tests are committed, but the combined 32-test suite has not yet been run in this session, and hosted GitHub Actions remains unverified. No test-pass claim is made for this new milestone until execution evidence is available.

Research interpretation: this is a deterministic two-resource orchestration baseline and a step toward H3 coordination. It is not autonomous resource discovery, adaptive planning, autonomous notation engineering, or AGI evidence. The next action is to execute and verify the expanded suite, then add a third genuinely distinct capability with measurable behavior.


### CI review and correction

The first hosted Actions run for the coordination work completed with 32 tests, one failure and one error. The detailed runner log showed (1) a test capability fixture advertised all PSR primitives, so the intended incompatibility test did not exercise a missing primitive, and (2) the pre-existing `test_agent_cli_can_write_scene_graph_json` test called `agent_cli_main` without importing it. Corrected the fixture to advertise only ellipse, retained a separate faulting capability for partial-failure testing, and imported the Layer 1 CLI main function. The failed run is retained as evidence; a subsequent run must verify the fixes.


A second CI run (run 87) passed the earlier CLI import and compatibility tests. It exposed one remaining test-fixture issue: the fault-injection interpreter was rejected during primitive compatibility checks, so the intended runtime failure was never reached. Updated that fixture to declare all PSR primitives, isolating the test to the coordinator's runtime failure-handling path. A fresh CI run is pending.


### Hosted CI verification completed

The corrected code passed hosted GitHub Actions run 91 on commit `416f3e0d8131a91fe2bfdca55d0c674c34e94647`. GitHub Actions ran the complete unittest discovery command on Python 3.11: **32 tests ran, all passed**. This includes the Layer 3 registry, compatibility checks, two-resource execution, failure isolation, and Layer 1 multi-output tests. This confirms the engineering test suite, not the research hypotheses about AGI.


## 2026-12-13 — First constrained notation-engineering cycle

The user asked to continue autonomous development and save this discussion. Work remains on `research/unh-three-layer-foundation`; `main` remains the baseline.

Reviewed the current PSR 0.1 validator and Layer 1 task authoring. Identified a concrete representational limitation: PSR 0.1 has four geometric primitives and a single constant `stroke_width` per operation, so it cannot directly express variable-pressure brushwork.

Implemented a bounded notation-engineering baseline in `src/painting/layer1/notation_engineering.py`. It identifies one explicitly catalogued gap (`variable_pressure_brushwork`), proposes a PSR 0.2 `brush_stroke` primitive, and validates a candidate contract and sample operation. The candidate uses ordered normalized points and one normalized pressure value per point. Unknown gap classes remain unresolved. The candidate status is `validated_candidate_not_registered`; PSR 0.1 is not modified and PSR 0.2 is not yet registered.

Added the proposal contract at `proposals/psr-0.2-brush-stroke/extension.json`, sample operation at `examples/proposals/brush-stroke-operation.json`, and tests for gap detection, unknown gaps, proposal generation, cardinality/range/style constraints, and end-to-end validation. Added the experiment report at `experiments/notation-engineering-psr-brush-stroke.md`.

Research boundary: the detector and proposal strategy are explicit, hand-specified rules for one known feature. This is a working constrained proposal/validation cycle, not open-ended autonomous notation invention and not AGI evidence. The next engineering milestone is a separate PSR 0.2 profile/parser and a brush-stroke interpreter, followed by visual comparisons against reference brush marks.

Test status at time of this entry: the new hosted workflow run has not yet completed; do not claim the expanded test suite passes until a successful Actions run is observed.


### Candidate-contract hardening and hosted verification

After the initial 41-test run, hardened candidate validation to check the complete primitive contract, exact constraints, source-gap provenance, and proposed status rather than merely checking the primitive name. Added tests that tampered primitive definitions and untraceable gap reports are rejected. Hosted GitHub Actions run 108 passed **43 tests** on Python 3.11 (commit `7e6851ca64e266bf11a4b4bc28bd80de1358147a`): https://github.com/yvsoucom/painting/actions/runs/49103390301.

The validated state is still `validated_candidate_not_registered`. The active PSR 0.1 validator, schema, and renderers were not changed by this extension proposal. This closes a small, bounded proposal-validation experiment; it does not close the broader H1 hypothesis or establish autonomous invention.


## 2026-12-13 — Isolated PSR 0.2 validator and brush-stroke SVG interpreter

Continued from the validated candidate and implemented a provisional PSR 0.2 profile in a separate module, leaving PSR 0.1 validation unchanged. Layer 2 now validates `brush_stroke` operations with ordered normalized points, one pressure value per point, finite/range checks, non-duplicate consecutive points, positive base width, and null fill. Existing PSR 0.1 primitives are accepted within a PSR 0.2 score using the existing stable validator's structural rules.

Added a Layer 3 SVG interpreter that converts pressure samples to a variable-width polygon outline. It advertises PSR 0.2 as a separate capability and returns per-operation traces. This is a geometric approximation; it does not model brush bristles, ink, water, paper absorption, or historical calligraphy/painting styles.

Added `schema/psr-0.2.schema.json` and `tests/test_psr_v0_2.py`. The first hosted run exposed a test assertion that assumed the primitive definition lived directly under a schema `properties` key; the actual schema uses `allOf`. The assertion was corrected. The current run is pending; its final test count and result will be recorded after CI completes.


### PSR 0.2 hosted verification

The corrected PSR 0.2 validator, schema, and brush-stroke interpreter passed hosted GitHub Actions run 125: **51 tests passed** on Python 3.11. Run: https://github.com/yvsoucom/painting/actions/runs/49103741247. The first failing attempt was caused by a test assertion that did not follow the schema's `allOf` nesting; the assertion was corrected and the full suite then passed.

The new renderer constructs a variable-width polygon from the pressure samples. It does not yet simulate physical brush dynamics, bristles, ink spread, paper texture, or historical style. PSR 0.2 is a provisional isolated profile, not yet registered as a stable notation release. Existing PSR 0.1 validation remains strict and unchanged.


## 2026-12-13 — Mixed-primitive PSR 0.2 misty-landscape score and CLI

Continued autonomous development on `research/unh-three-layer-foundation`. Reviewed the current package entry points and confirmed that `painting-psr` is explicitly tied to PSR 0.1. To preserve compatibility, added a separate `painting-psr-v0-2` command backed by `painting.cli_v0_2` at the package application layer; it validates scores with the Layer 2 PSR 0.2 validator and renders through the Layer 3 brush-stroke interpreter. Registered the new command in `pyproject.toml` without changing the existing PSR 0.1 command.

Added `examples/first-misty-landscape-v0.2.psr.json`, a 15-operation score combining legacy geometric regions with pressure-sampled strokes for mountain contours, mist, water marks, tree trunk/branches, and foreground contour. Added CLI tests for validation, SVG output, and rejection of PSR 0.1 input by the version-specific command. Added the reproduction and limitations report at `experiments/psr-0.2-misty-landscape-vertical-slice.md`.

The score is manually authored and the SVG interpreter remains a geometric pressure-width approximation. It does not simulate brush bristles, ink/water/paper interactions, traditional painting styles, or semantic composition. No reference-image comparison or human visual-quality evaluation has been performed. These files establish a reproducible mixed-notation software slice only; they do not establish painting quality, autonomous Layer 1 behavior, or AGI. Hosted CI is pending for this commit series.


### PSR 0.2 landscape CI test correction

Hosted Actions run 145 executed 54 tests. The new landscape score validated and rendered, and 53 tests passed. The only failure was a test expectation: it counted 13 polygons but the score correctly emits 14 because the water region is also represented as a polygon. Corrected the expected count to 14. This was a test assertion error, not a renderer failure; the corrected full-suite run is pending. Run: https://github.com/yvsoucom/painting/actions/runs/49106568681.


### PSR 0.2 CLI layer-boundary correction

A post-implementation architecture review found that the CLI entry module had initially been placed under the Layer 2 package even though it orchestrates Layer 2 validation and Layer 3 interpretation. Moved it to the package application layer as `painting.cli_v0_2`, updated the console-script entry point and tests, and removed the misplaced module. This keeps Layer 2 focused on notation validation and Layer 3 focused on interpretation. The functional behavior is unchanged; hosted CI for the refactor is pending.


### PSR 0.2 landscape and CLI hosted verification

After correcting the polygon-count test expectation, hosted GitHub Actions run 146 passed all **54 tests** on Python 3.11. A subsequent architecture cleanup moved the CLI module out of Layer 2 into the package application layer (`painting.cli_v0_2`), preserving the three-layer boundary. Hosted Actions run 155 then passed all **54 tests** again on the refactored branch head: https://github.com/yvsoucom/painting/actions/runs/49106780604. The tested commit was `6be290dd5313b0bf29a5f262b39ea86eaa524491`. This verifies the test suite and CLI behavior, not visual fidelity or painting quality.


### PSR 0.2 quantitative test import correction

The first CI attempt after adding quantitative pressure-width and complete-trace tests failed during test-module import: the patch had inserted a literal backslash-n between imports. Corrected it to a real line break. No product-code failure was reported in that run; the new tests had not yet executed. Fresh hosted verification is pending. Run: https://github.com/yvsoucom/painting/actions/runs/49107014890.


A follow-up inspection showed the first automated replacement had not matched the literal escape sequence, so run 164 repeated the same import-time error. Replaced the exact literal backslash-n with a real newline and verified the source line before committing. This is recorded separately rather than silently rewriting the previous correction. Fresh CI is pending. Run 164: https://github.com/yvsoucom/painting/actions/runs/49107064681.


### Quantitative pressure and full-score trace verification

Added a numerical pressure-width test: on a 100 × 100 canvas, a 20-pixel base width with pressure samples 0.25 and 0.75 yields local full widths of 5 and 15 pixels under the current linear rule. Added a full-score test confirming deterministic repeated SVG output and a 15-entry trace in the same order as the notation operations, with every entry marked rendered. Hosted GitHub Actions run 168 passed **56 tests** on Python 3.11: https://github.com/yvsoucom/painting/actions/runs/49107143742. The test verifies the implementation's declared linear mapping, not a physical brush law or aesthetic fidelity.


## 2026-12-13 — Provenance-first reference set and notation-derived structural analysis

Continued autonomous work on `research/unh-three-layer-foundation`; `main` remains the baseline. Reviewed the PSR 0.2 validator, renderer, CLI, Layer 1 baseline, project plan, and existing tests before choosing the next step.

### Reference collection

Researched public-domain Chinese landscape records in The Metropolitan Museum of Art Open Access collection. Added `knowledge/reference-set-v0.1.json` with four object records and direct IIIF image URIs: Wu Tao, object 1986.267.62; an unidentified Ming-period landscape, object 26.114.2; Wu Xizai, object 1986.267.24; and an unidentified work in the style of Kuncan, object 45.97.7. Each source page marks its image Public Domain. The manifest preserves artist/date/medium/dimensions and distinguishes the Met's curatorial note from future project annotations. Images have not been downloaded into the repository; annotation status remains metadata_only and evaluation_split remains unassigned. This is a starter set, not a representative benchmark.

Added `experiments/reference-collection-and-evaluation-protocol-v0.1.md` defining provenance classes, a future held-out split, annotation dimensions, and separate human quality dimensions. No visual labels or aesthetic ratings have been fabricated.

### Layer 3 structural analyzer

Added `src/painting/layer3/score_analysis.py` with `analyze_score_v0_2`. It validates the PSR 0.2 score and emits operation/role/primitive counts, normalized per-role bounds and sequence positions, brush centerline length, pressure mean/standard deviation, and explicitly uncalibrated geometric ink/filled-area proxies. The ink proxy integrates segment length × base width × mean endpoint pressure × opacity; filled polygon area is summed without overlap correction. These metrics derive from the notation instance, not pixels, and are not aesthetic, depth, historical-style, or semantic judgments.

Added unit tests and a PSR 0.2 CLI `analyze` subcommand, with a reproducible experiment note. The existing PSR 0.1 CLI is not changed. During test construction, the proxy expectations were recalculated directly from the formula (352 px² ink proxy and 375 px² filled-polygon proxy for the test fixture) before verification.

Research interpretation: this creates provenance-aware evaluation infrastructure and a notation-derived feedback signal. It does not yet compare rendered output with historical references, validate visual quality, or make Layer 1 adaptive. Hosted CI is pending.


### Structural-analysis CLI test correction

Hosted Actions run 186 executed 61 tests and failed only because the CLI test expected 11 brush-stroke operations in the 15-operation landscape. Counting the score operations gives 10 brush_stroke entries; the remaining five operations are legacy primitives. Corrected the test expectation to 10. The failure was an incorrect test fixture expectation, not an analyzer runtime failure. Fresh hosted verification is pending. Run: https://github.com/yvsoucom/painting/actions/runs/49108243177.


### Structural analysis hosted verification

After correcting the landscape's brush-stroke count expectation from 11 to 10, hosted GitHub Actions run 189 passed all **61 tests** on Python 3.11: https://github.com/yvsoucom/painting/actions/runs/49108304954. This verifies the structural analyzer and CLI against the current test fixtures. It does not validate visual fidelity or aesthetic quality. The four Met reference records remain metadata-only and unsplit.


## 2026-12-13 — Reference acquisition and annotation contract

Following the instruction to continue and preserve the discussion, the next reference-data milestone was implemented on research/unh-three-layer-foundation.

- Added schema/annotation-0.1.schema.json as a versioned JSON Schema contract.
- Added painting.knowledge.annotations.validate_annotation_record as a dependency-free runtime validator.
- Kept source metadata, institution-attributed curatorial interpretations, human visual annotations, and model inferences in separate fields. Human records require annotator/rubric provenance, timestamp, confidence, rationale, observations, and optional normalized regions. Model records require model/version/method provenance.
- Added an explicitly empty metadata-only example for Met object 1986.267.62; it contains no invented human labels or model inferences.
- Added scripts/acquire_met_references.py. It only accepts HTTPS Met IIIF main-image endpoints, constrains filenames, limits response size, checks image media type/signature, writes atomically, and records SHA-256, byte size, media type, and local path in a separate acquired manifest. It does not modify the curated source manifest or change rights/annotation/split fields.
- Added tests for annotation provenance separation, metadata-only restrictions, normalized region bounds, image acquisition checksum metadata, source-manifest immutability, and host allowlisting.
- Added experiments/reference-acquisition-and-annotation-schema-v0.1.md with reproduction instructions and explicit limitations.

The environment could not retrieve the Met binary image endpoints. Therefore no downloaded images or real image checksums are claimed. The acquisition path is tested with a deterministic mocked response; real downloads, image inspection, human annotation, and split assignment remain pending. The annotation schema and runtime validator passed hosted CI run 201 (67 tests on Python 3.11). This milestone does not establish visual fidelity, aesthetic quality, or AGI.


## 2026-12-13 — Met reference images acquired and committed

The first acquisition attempt from the assistant's local execution environment could not retrieve the Met image endpoints. Rather than claiming success, a dedicated GitHub Actions workflow was added and run on the research branch.

- Workflow: .github/workflows/acquire-met-references.yml
- Successful acquisition run: https://github.com/yvsoucom/painting/actions/runs/49109496938
- The workflow downloaded all four Met IIIF JPEG images, generated knowledge/reference-set-v0.1.acquired.json, and committed the image files plus acquired manifest to research/unh-three-layer-foundation.
- Image files: data/reference_images/met-1986-267-62.jpg; met-26-114-2.jpg; met-1986-267-24.jpg; met-45-97-7.jpg.
- The bot commit is 132a4ebe2cb5b590c74c7480414596a2726a76d6.
- The acquired manifest records each source object, original Met IIIF URI, file path, byte size, media type, and SHA-256. Independently recomputed SHA-256 values for all four downloaded files matched the manifest exactly.
- The images were visually sanity-checked as valid scans. No human annotations, model-generated labels, aesthetic scores, or evaluation split assignments were created; every record remains metadata_only and unassigned.
- Added a repository test that checks all four committed image files exist and match the byte counts and SHA-256 hashes in the acquired manifest.
- Hosted GitHub Actions run 218 passed all 68 tests on Python 3.11: https://github.com/yvsoucom/painting/actions/runs/49109646080.

The images are now durable repository assets rather than 30-day-only workflow artifacts. The separate curated source manifest remains unchanged; the acquired manifest is a distinct record of downloaded bytes and checksums. This completes acquisition/provenance, not the human annotation or benchmark-design stage.


## 2026-12-13 — Human annotation pilot rubric prepared

With the four source images now committed and checksum-verified, the next stage was prepared without inventing annotations or ratings.

- Added knowledge/annotation-rubric-v0.1.json and experiments/human-annotation-rubric-v0.1.md.
- Defined five separate ordinal dimensions: composition coherence, spatial legibility, brush-mark articulation, tonal/wash organization, and negative-space integration. Each has explicit 1–5 anchors and written-evidence requirements.
- Added reviewer blinding guidance, independent dual-review requirements, missingness handling, region-coordinate guidance, separate adjudication records, and ordinal inter-rater analysis recommendations.
- Extended annotation-0.1.schema.json and the Python runtime validator with optional per-dimension ratings. Scores must be integers from 1 to 5, use known rubric dimension IDs, include a rationale, and cannot duplicate a dimension within one reviewer record.
- Added empty metadata-only annotation templates for all four Met objects. Curatorial notes remain separately attributed; none are converted into human labels.
- Added tests for all four templates and valid/invalid rubric ratings.
- Hosted GitHub Actions run 235 passed all 70 tests on Python 3.11: https://github.com/yvsoucom/painting/actions/runs/49110106734.

The rubric is proposed for a pilot and has not been expert-validated. No human ratings have been entered. The images remain metadata_only and evaluation_split=unassigned. Next work is to seek independent reviewers, pilot the rubric, report agreement/missingness, and only then design a held-out split. This milestone does not measure aesthetic quality or establish AGI.


## 2026-12-13 — Catalog-blinded reviewer package generated

The next stage converts the annotation rubric into an operational independent-review package.

- Added scripts/build_blinded_review_pack.py. It verifies every reference image against the acquired manifest's SHA-256 and byte count before packaging.
- The reviewer ZIP contains four renamed images (painting-001 through painting-004), rubric JSON/guide, instructions, and an empty rating template. It excludes artist names, titles, dates, object numbers, source-page URLs, curatorial notes, and the identity key.
- The alias-to-object identity key is written separately to a private runner path and is not committed or uploaded. The workflow uploads only the reviewer ZIP.
- Added tests proving the ZIP has four images, omits catalog identifiers and curatorial text, keeps the identity key outside the archive, and rejects a checksum mismatch.
- Added .github/workflows/prepare-blinded-review-pack.yml and experiments/blinded-review-package-v0.1.md.
- Important limitation: this is catalog-blinding, not guaranteed anonymity. A reviewer may recognize a painting, inscriptions, seals, or identify it through external search. The reviewer instructions disclose this limitation and ask reviewers to disclose recognition and avoid lookup.
- Successful package workflow: https://github.com/yvsoucom/painting/actions/runs/49110974340. It generated a four-image package. ZIP SHA-256: 32479859c30655728a43d3866f697991bfba3620f735181c54f1329f2d56329e.
- Artifact: blinded-painting-review-pack-v0.1 (GitHub artifact ID 16674104693; artifact digest sha256:dd8f872283be7bbfab33310b2eb0797cdc032a216b599702ad9c9b489b1179a6; expires 2027-01-12).
- The simultaneous hosted test run passed all 72 tests on Python 3.11: https://github.com/yvsoucom/painting/actions/runs/49110974334.

No reviewer has yet submitted ratings. The four images remain unannotated and unassigned to evaluation splits. The next work is to add a submission-validation and inter-rater analysis path, then request independent domain review. Do not infer artistic quality or AGI from package generation.


## 2026-12-13 — Reviewer submission validation and agreement analysis

The workflow now includes the post-review analysis path, while keeping synthetic test fixtures separate from real research observations.

- Added scripts/analyze_reviewer_submissions.py. It validates reviewer pseudonyms, rubric version, timezone-aware timestamp, independent-review confirmation, exact image coverage, unique image IDs, valid 1–5 ratings with rationales, and explicit missingness for every unrated dimension.
- Added pairwise, dimension-specific raw agreement and quadratic weighted Cohen's kappa using pairwise complete ratings. Missing values are not imputed; kappa is null when expected disagreement is zero or no pairs are available.
- Added tests/test_reviewer_submission_analysis.py with synthetic fixtures for valid reviews, missingness, incomplete/invalid submissions, duplicate reviewers, unknown images, and the constant-rating kappa edge case. These fixtures test software only and are not empirical painting assessments.
- Added experiments/reviewer-submission-analysis-v0.1.md and updated README/PROJECT_PLAN.
- Hosted GitHub Actions run 254 passed all 77 tests on Python 3.11: https://github.com/yvsoucom/painting/actions/runs/49111203207.

No independent human submissions have been received. Therefore no empirical agreement coefficient, quality score, or evaluation split exists. The four-image sample is too small for stable reliability claims even after pilot ratings. Preserve original submissions and any later adjudication separately.


## 2026-12-13 — Private reviewer submission intake

To complete the review data lifecycle, a local-only intake path was added.

- Added scripts/intake_reviewer_submissions.py. It validates an entire intake batch before writing, enforces unique pseudonymous reviewer IDs, rejects duplicate submissions, preserves exact original JSON bytes, and records SHA-256, byte size, original filename, storage path, and UTC receipt time.
- Added .gitignore rules for private/reviewer_submissions/, the private catalog identity key, and generated ZIP output. Raw reviewer submissions and the identity key must not be committed to the public repository.
- Added tests/test_reviewer_submission_intake.py for byte-preserving intake, hash recording, duplicate rejection, and unsafe pseudonym rejection before any output is created.
- Added experiments/private-reviewer-submission-intake-v0.1.md and updated README/PROJECT_PLAN.
- Hosted GitHub Actions run 265 passed all 80 tests on Python 3.11: https://github.com/yvsoucom/painting/actions/runs/49111490253.

No real reviewer submissions have been received. The intake/analysis tools are ready for use when independent reviewers return completed forms. Synthetic fixtures remain software tests only.


## 2026-12-13 — Reference image integrity and image-space feature extraction

Continued the Stage 2 grounding work on `research/unh-three-layer-foundation`; `main` remains the stable baseline.

Added `src/painting/layer3/reference_images.py` with two separate functions:
- `verify_reference_manifest` checks unique reference IDs/paths, safe relative paths, acquisition flags, file existence, SHA-256, byte size, image decoding, detected dimensions/format, and media type. It also reports duplicate content hashes.
- `analyze_reference_image` extracts deterministic grayscale features: normalized luminance mean/stddev, thresholded dark-pixel occupancy, adjacent-pixel edge density, a coarse 4×4 dark-occupancy grid, and coarse tonal variation. Images are resized to a maximum 256-pixel side with Pillow LANCZOS.

Added command-line scripts and installed entry points:
- `painting-reference-verify`
- `painting-reference-analyze --output <path>`

Added synthetic PNG unit tests for checksum/size mismatches, path traversal, deterministic bounded feature output, and grid parameter validation. Pillow is now an explicit runtime dependency and CI installs the package before running tests. CI also verifies the four committed reference images and runs image-space analysis against them.

Interpretation boundary: these are reproducible pixel statistics only. They do not recognize objects, infer semantic composition, distinguish brushwork from paper/compression artifacts, assess historical authenticity, or measure artistic quality. They do not create model-inference records or substitute for human annotation. All four references remain `metadata_only` and `evaluation_split=unassigned`; no human ratings or benchmark splits are claimed.

The detailed protocol is recorded in `experiments/reference-image-integrity-and-features-v0.1.md`. Hosted GitHub Actions run 282 succeeded on commit `fe69afd41d51c5419ae017e35b4ca234a7acbc27`: all 86 unit tests passed on Python 3.11, the integrity command verified all four images, and the feature command analyzed all four images. The run emitted no Pillow `getdata` deprecation warning after pixel access was changed to `tobytes()`. Verified image dimensions were 457×1200, 1200×900, 471×1200, and 483×1200. Run: https://github.com/yvsoucom/painting/actions/runs/49129402042. These results confirm software and file integrity only; they do not establish semantic or aesthetic validity.


## 2026-12-14 — Expanded Met reference candidates and API-verified acquisition

Continued the reference-data work without manufacturing human annotations. The four-image v0.1 collection is not adequate for meaningful evaluation, so a separate candidate manifest `knowledge/reference-candidates-met-v0.2.json` adds six additional Chinese landscape records from The Metropolitan Museum of Art: Wu Guxiang (737778), Hu Zhang (737742), Ren Xiong (737762), Tang Yifen (36151), Hu Yuan (36163), and Xu Xiang (36180). The object pages report Public Domain status and provide the catalog metadata recorded in the candidate manifest.

The acquisition script was extended so a candidate may specify a Met object ID rather than a guessed image URI. At runtime it queries the official Met object API, requires matching object ID and `isPublicDomain=true`, checks that the returned object URL matches the curated object page, validates the primary-image URI against the approved Met IIIF host/path, then downloads and hashes the image. Existing direct-image-URI acquisition remains supported.

Added `tests/test_met_dynamic_acquisition.py` with mocked API/image responses for success, non-public-domain rejection before image download, and object-page mismatch rejection. Added a dedicated GitHub Actions workflow to acquire the six candidates, verify checksums and image metadata, extract the descriptive pixel features, and upload a temporary ZIP artifact. It does not commit the new image binaries or acquired manifest automatically.

The six records remain candidates, not acquired/verified data, until the workflow completes. They remain `metadata_only` and `evaluation_split=unassigned`. No labels, human ratings, benchmark splits, or claims of representativeness have been added. The source candidate manifest is separate from v0.1 to preserve the original four-reference baseline.


### Hosted acquisition result and correction (2026-12-14)

The first candidate acquisition run failed before downloading images because the Met API's `primaryImage` URLs use the separate `images.metmuseum.org/CRDImages/...` CDN, not the `collectionapi.metmuseum.org` IIIF host. The failure was preserved as a useful integration finding; no image was accepted from that failed attempt.

Updated the URL allowlist to support both:
- Met IIIF `collectionapi.metmuseum.org/api/collection/v1/iiif/.../main-image`
- Met primary image CDN `images.metmuseum.org/CRDImages/...jpg`

The next hosted run 2 succeeded. The Met API confirmed `isPublicDomain=true` for all six candidates; the acquisition workflow downloaded six JPEGs, and the integrity report returned `valid=true`, `item_count=6`, `verified_count=6`. All six passed file size, SHA-256, media type, and image decoding checks; image-space analysis completed for all six. Dimensions and checksums are recorded in `experiments/expanded-met-reference-candidates-v0.2.md`.

Artifact: https://github.com/yvsoucom/painting/actions/runs/49132131594/artifacts/16683980665
Artifact ZIP SHA-256: `7cd34c7e46ad19b11e6000a20f4ffdc3bd4e3831e8d53c1ee3403e9c0cdfc31a`.
Artifact expires 2027-01-12. The workflow artifact contains the six images, acquired manifest, and feature report; the images and acquired manifest were not committed as permanent repository assets.

The standard hosted test suite also passed 89 tests on Python 3.11 in run 298. The six records remain `metadata_only` and `evaluation_split=unassigned`; no human ratings, labels, benchmark split, or quality claims were generated.


## 2026-12-14 — Expanded ten-image blinded human-review workflow

Following the user's instruction to continue and save the work, extended the review-preparation pipeline without fabricating human annotations.

Added a dedicated GitHub Actions workflow that reacquires the six v0.2 Met candidates through the existing API-checked public-domain acquisition script, verifies their image integrity, combines their acquired manifest with the original four-image v0.1 acquired manifest in a temporary ordered review pool, and invokes the existing checksum-verifying blinded-package builder. The workflow asserts exactly ten unique images and ten review-template rows, assigns aliases painting-001 through painting-010, and uploads only the reviewer ZIP. The catalog identity key remains in a separate ephemeral runner path and is not uploaded.

Generalized reviewer intake CLI documentation to use an explicit manifest matching the exact package image order and count. Added a ten-image synthetic intake test and generalized the agreement-analysis warning so it no longer assumes every future review set contains four images.

The v0.2 package is a catalog-blinded convenience-sample pilot, not guaranteed anonymity and not a representative benchmark. The original four-image and six-candidate manifests remain separate; no source manifest was rewritten, no evaluation split was assigned, and no human rating was created. The coordinator must preserve the exact ten-item merged manifest privately with the identity key for later submission intake. Hosted workflow execution is the next verification step.


### Hosted verification and correction

The expanded reviewer-package workflow completed successfully as GitHub Actions run 1. It reacquired and integrity-checked the six v0.2 candidates, combined them with the four v0.1 references in a temporary manifest, built the ten-image package, asserted ten images and ten ordered template entries, and uploaded only the reviewer ZIP. Artifact SHA-256: de4a2b5ffa912d9b0ceaf1a13cdaac92e5a7fee9ab2ca630359bb78cd3628dd6; artifact URL: https://github.com/yvsoucom/painting/actions/runs/49134610177/artifacts/16683809641; 30-day retention.

The first standard CI run (307) found one stale test assertion tied to the exact wording of the old four-image reliability warning. The warning was generalized to variable-size small/convenience samples while retaining the caution; standard CI run 315 then passed all 90 tests on Python 3.11. The expanded review workflow remained successful.

Operational note: the temporary merged manifest and identity key are deliberately not uploaded. Before accepting reviews, the coordinator must reconstruct the exact item order from the original four-item acquired manifest plus the six-item acquired candidate artifact, then regenerate and securely retain the alias key locally. The artifact contains no identity key. No human ratings or evaluation split have been created.


## 2026-12-14 — Reproducible coordinator-side reconstruction for the ten-image review pool

The coordinator reconstruction gap has been addressed in `scripts/reconstruct_review_pool_v0_2.py`. It consumes the retained acquisition artifact from run 2, verifies the published outer ZIP SHA-256, checks the nested ZIP layout, requires the exact four baseline IDs followed by the exact six candidate IDs in their original order, and extracts only the six candidate image files into a private workspace. The candidate manifest is preserved as acquired except for local paths needed to resolve the extracted files. The script writes the merged ten-item manifest and invokes the existing blinded-pack builder, which independently verifies each image's SHA-256 and byte size before generating the reviewer ZIP and alias identity key.

The script also verifies that the reviewer ZIP contains ten image files and ten template rows with aliases `painting-001` through `painting-010`, that the identity key is not inside the reviewer ZIP, and that the key has the same alias sequence. The private output directory `private/coordinator-review-v0.2/` is now gitignored. Documentation gives the reconstruction command and exact manifest paths for intake and agreement analysis.

Added unit tests for fixed-order composition, rejection of changed ordering/incomplete candidate lists, nested artifact extraction, and acquisition-artifact digest mismatch. These are software tests only. The coordinator must still protect the identity key and wait until independent ratings are locked before using it to interpret aliases. No real reviewer submission or human rating has been received. Work remains on `research/unh-three-layer-foundation`; `main` is unchanged.


### Hosted verification

The PSR test workflow completed successfully as run 376: all 97 tests passed on Python 3.11, including an end-to-end synthetic reconstruction that generates the merged manifest, separate identity key, and reviewer ZIP for exact ordering, nested acquisition ZIP extraction, and artifact-digest rejection. The acquired four-image reference dataset verification and feature-analysis workflow steps also completed successfully. This validates the implementation and fixtures; it does not substitute for the coordinator's local execution of the full reconstruction command against the original acquisition artifact and baseline image files. The original acquisition artifact's downloaded outer ZIP SHA-256 matched the published digest. No reviewer ratings have been received.


A final path-resolution hardening change made relative baseline-manifest paths resolve from the supplied repository root rather than the caller's current working directory. Follow-up GitHub Actions run 388 passed all 97 tests, including the end-to-end synthetic reconstruction test, and both baseline image verification and feature analysis steps completed successfully.


## 2026-12-14 — Adopt human-knowledge-guided notation development and reconstruction; retire reviewer intake as the primary method

The user clarified the intended experiment: no independent human-review panel and no reviewer JSON submissions. Humans contribute established painting knowledge; the Layer 1 agent uses that knowledge to develop/adapt the notation system and author painting-specific notation instances; Layer 2 stores the formal notation and instances; Layer 3 interprets and simulates the painting; then a knowledgeable human compares the original and simulated images, identifies concrete discrepancies, and supplies corrective knowledge. The agent determines whether each correction calls for a notation-system change, notation-instance change, implementation/capability change, or revised plan, and the experiment preserves the iterations.

This is a human-knowledge-guided development and iterative reconstruction evaluation loop, not a blinded-rating study. Human-provided knowledge and feedback must be attributed and distinguished from agent-generated decisions. Human comparison observations are qualitative evidence tied to image pairs and iterations; do not invent numeric ratings or claim independent expert validation. The ten-image collection remains a small development/reconstruction case set, not a representative or held-out benchmark if used for tuning.

Created `experiments/human-knowledge-guided-reconstruction-v0.1.md` as the active protocol. Updated README and PROJECT_PLAN to make this the primary workflow and remove reviewer intake/ratings as prerequisites. Recast the expanded blinded-package record as historical/legacy tooling. Reviewer ZIP generation, identity key, intake scripts, and agreement analysis are retained for reproducibility but are not part of the active experiment. No reviewer JSON files are expected; `incoming/reviewer-submissions/` may remain absent or empty.


## 2026-12-14 — Provenance-aware painting knowledge resource

Continued the adopted human-knowledge-guided reconstruction workflow. Added `knowledge/painting-knowledge-v0.1.json` as an intentionally empty, machine-readable capture template and `experiments/painting-knowledge-capture-guide-v0.1.md` as the operational guide. The knowledge contract distinguishes established principles, technique descriptions, human task instructions, task-specific observations, inferences, and uncertain hypotheses; it requires source/provider, scope, date, confidence, limitations, and intended use. The guide requires Layer 1 to trace notation decisions to knowledge-entry IDs and to distinguish human-supplied knowledge from agent-generated inference. Human comparison remains a qualitative correction loop, not an independent reviewer panel. No painting knowledge entries, expert endorsements, or new experiment results have been fabricated. README and PROJECT_PLAN now link and describe these resources. Work remains on `research/unh-three-layer-foundation`; `main` is unchanged.


## 2026-12-14 — Progressive painting knowledge development sequence

Decided to begin with general cross-style task foundations, then add material/technique and landscape-element knowledge, followed by style-/school-/period-specific knowledge, and finally reference-specific observations and comparison feedback. This is an engineering sequence intended to avoid prematurely encoding one style as universal. Added `knowledge/painting-knowledge-taxonomy-v0.1.json` as an organizational scaffold and linked it from the knowledge capture guide, machine-readable knowledge base, README, and PROJECT_PLAN. The taxonomy labels are capture prompts, not validated art-historical propositions. The knowledge base remains empty until attributable human knowledge, sources, or explicitly labeled task instructions are supplied. No claims of expert consensus or completed human knowledge capture are made.


## 2026-12-14 — First read-only Painting Knowledge-to-Notation Agent

The user authorized continuation and saving the discussion. Work remains on `research/unh-three-layer-foundation`; `main` remains unchanged. The adopted methodology remains human-knowledge-guided reconstruction, not an independent reviewer panel.

Inspected the current PSR 0.1 and 0.2 schemas/validators, Layer 1 notation-engineering baseline and task agent, Layer 3 capability registry, the mixed-primitive PSR 0.2 landscape example, knowledge capture template/taxonomy/guide, and existing tests.

Implemented `src/painting/layer1/knowledge_notation.py` as a deterministic, read-only first vertical slice. It validates required provenance fields and unique knowledge IDs; maps explicitly listed topics to declared PSR affordances; reports `partial`, `unsupported`, or `unmapped`; carries source/provider/date/scope/confidence into each result; and emits candidate requirements linked to knowledge IDs. A partial mapping is explicitly a low-level representational proxy, not full semantic or artistic coverage. Unknown topics remain unmapped rather than being guessed. The analysis never edits the knowledge base, PSR schemas, or notation instances and never registers an extension.

Added `painting-knowledge-notation KNOWLEDGE.json --output REPORT.json` to the package CLI entry points. Added seven tests covering an empty knowledge base, partial mapping/provenance, unsupported topic proposal status, unknown topics, duplicate IDs, missing provenance, and deterministic output. Test-only statements are synthetic fixtures and are not added to the real knowledge resource.

The actual knowledge resource remains empty (`entries: []`); therefore the first live CLI run should report zero analyzed entries and zero candidate requirements. The current PSR capability map is an explicit engineering inventory for the existing prototype, not a validated taxonomy of painting concepts. No notation change, human comparison, or art-historical claim is made by this tool.

Hosted CI has not yet been observed for this change. Do not report the new tests as passed until a successful workflow run is checked. Next step after CI: run the CLI against the empty knowledge template, then capture attributable human knowledge or source-grounded entries and analyze their representational requirements.


### Hosted verification — Knowledge-to-Notation Agent

GitHub Actions run 418 completed successfully on commit `d0c61853a9d2c1f3fb304a8b4c04b9c3ee32787e`: **104 tests passed** on Python 3.11. The seven new knowledge-to-notation tests all passed. Package installation, the full existing unit-test suite, acquired-reference integrity verification, and image-space analysis also completed successfully. Run: https://github.com/yvsoucom/painting/actions/runs/49151450587.

This verifies software behavior and repository checks. The actual knowledge resource is still empty, so the hosted run did not demonstrate coverage of real human painting knowledge, notation discovery, image reconstruction quality, or human comparison. The next step remains to execute the CLI against the empty template as a smoke test and then populate the knowledge resource only with attributable human knowledge or source-grounded entries.
