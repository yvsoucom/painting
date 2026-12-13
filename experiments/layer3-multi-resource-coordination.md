# Layer 3 Registry and Multi-Resource Coordination

**Date:** 2026-12-13  
**Status:** Implemented on the research branch; test execution and hosted CI are pending verification.

## Research question

Can Layer 1 plan one notation instance and coordinate multiple independently declared Layer 3 capabilities, retaining a separate result, trace, and provenance record for each resource?

## Implementation

- `CapabilityRegistry` registers interpreters through their declared capability contracts and rejects malformed or duplicate identifiers.
- Selection matches notation name/version and output media type, then checks that the capability supports every primitive present in the PSR score.
- `MultiResourceCoordinator` validates one PSR score, executes each requested output independently, and aggregates per-resource output, trace, capability version, and error.
- Aggregate status is `completed`, `partial`, or `failed`; a failed resource does not erase successful sibling outputs.
- Layer 1's `run_multi_output` authors one PSR instance and routes it to both SVG and scene-graph implementations, without changing the notation instance between executions.

## Test coverage added

The new tests cover registry discovery, duplicate registration, missing output capability, notation-version mismatch, primitive incompatibility, two-resource execution, partial failure, total failure, empty requirements, Layer 1 dual-output execution, single-output execution, and rejection of unknown output formats.

The previous baseline had 21 locally passing tests. The 12 new tests have been committed, but this session has not yet established a local test run or a hosted GitHub Actions result for the combined suite. Therefore, the new suite is **not yet reported as passing**.

## Research interpretation

This advances the engineering interface for H3 (coordination of specialized implementations) from single-resource selection to a two-resource execution path with provenance and failure isolation. It remains a deterministic orchestration baseline. It does not demonstrate autonomous capability discovery, dynamic planning, learned coordination, semantic cross-notation mapping, autonomous notation-system engineering, or the controlled benefit required by H7.

Both current resources still consume the same PSR 0.1 score and are simple deterministic implementations. The scene graph is a structural projection, not an independent visual understanding system.

## Next validation

1. Run the complete test suite and fix any failures.
2. Verify hosted CI and record the exact run.
3. Add contract tests for malformed capabilities and PSR-version mismatch.
4. Add a third genuinely distinct resource (for example, a visual quality evaluator) only after defining its measurable input/output contract.
5. Compare single-resource and coordinated runs under matched tasks before making claims about coordination benefit.


## CI diagnostic update

The first hosted run (run 81, commit b20cf0f) executed 32 tests and failed two: the narrow-capability fixture accidentally declared every primitive as supported, and an existing Layer 1 CLI test omitted its `main` import. Both causes have been corrected in commits 2e27f39 and 57d0945. A fresh hosted run is required before claiming the suite passes.


A second hosted run (run 87, commit 57d0945) confirmed the earlier CLI error and primitive-compatibility fixture were fixed. One partial-failure test still failed because the simulated faulting interpreter did not declare support for the score's primitives, so compatibility validation correctly prevented execution before the injected runtime error. The fault-injection fixture now declares all primitives; the next run will verify actual failure isolation.


## Verification result

Hosted GitHub Actions run 91 completed successfully on commit `416f3e0d8131a91fe2bfdca55d0c674c34e94647`. The workflow ran `python -m unittest discover -s tests -v` on Python 3.11 and reported **32 tests, all passing**. The earlier failed runs remain documented as diagnostic history; run 91 is the successful verification result for the corrected code.
