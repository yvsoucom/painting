# Reference Acquisition and Annotation Contract v0.1

**Status:** Acquisition tooling and annotation contract implemented; image acquisition and human annotation remain pending  
**Date:** 2026-12-13

## Acquisition

The curated source manifest remains knowledge/reference-set-v0.1.json and is never modified by the downloader. Run from the repository root:

```bash
python scripts/acquire_met_references.py \
  --manifest knowledge/reference-set-v0.1.json \
  --download-dir data/reference_images \
  --output-manifest knowledge/reference-set-v0.1.acquired.json
```

The script accepts only HTTPS Met IIIF main-image URLs on collectionapi.metmuseum.org, restricts IDs to safe filename characters, limits each response to 50 MiB, checks the declared JPEG/PNG/WEBP media type against the file signature, writes image files atomically, and records the local path, byte count, media type, and SHA-256 digest in a separate acquired manifest. It does not change rights statements, annotation status, or evaluation split. Review the generated manifest and verify the image files before using them. The downloader does not constitute a legal review or visual annotation.

The initial local execution environment could not retrieve the binary image endpoints. The dedicated GitHub Actions acquisition workflow then downloaded all four JPEGs, generated the acquired manifest, and committed the images and manifest to the research branch. The images were visually sanity-checked and each committed file's byte count and SHA-256 were independently verified against the acquired manifest. The CI test suite now checks the committed bytes against all four recorded hashes. No human visual annotations or evaluation split assignments have been created.

## Annotation record

- Schema: schema/annotation-0.1.schema.json
- Python validation contract: painting.knowledge.annotations.validate_annotation_record
- Four empty metadata-only examples: examples/annotations/*.annotation.json
- Pilot rating rubric: experiments/human-annotation-rubric-v0.1.md and knowledge/annotation-rubric-v0.1.json

The record keeps institutional source metadata, attributed curatorial interpretations, direct human annotations, and model inferences in separate fields. Human annotations include annotator identity, rubric version, timestamp, confidence, rationale, observations, and optional normalized image regions. Model inferences include model name/version, method, timestamp, confidence, and observations. A metadata-only record cannot contain human or model labels. An annotated/reviewed record requires at least one human annotation. Human annotations may carry optional ordinal ratings for the five dimensions defined by rubric v0.1; each rating requires a 1–5 integer score and a written rationale. The rubric is proposed for a pilot and is not expert-validated; no ratings have yet been entered.

The schema is the interchange contract; the Python validator is the runtime validation path currently covered by tests. JSON Schema format keywords may require format-checking support in downstream validators.

## Research controls

Do not assign development/validation/test splits until images have been acquired, inspected, and sampled under a written split protocol. Do not convert institutional descriptions into human observations or model labels. Do not invent annotations to fill the template. The four-object starter set is not representative and is not yet a benchmark.
