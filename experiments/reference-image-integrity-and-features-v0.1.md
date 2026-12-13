# Reference Image Integrity and Pixel Feature Protocol v0.1

**Status:** Implemented and hosted-verified (GitHub Actions run 282)  
**Date:** 2026-12-13

## Purpose

Add a reproducible Layer 3 path that checks the acquired reference-image files and extracts a small, explicitly descriptive set of image-space measurements. This complements the existing notation-derived PSR score analyzer; it does not replace human visual annotation.

## Integrity verification

`painting-reference-verify` reads `knowledge/reference-set-v0.1.acquired.json` and checks:
- unique non-empty reference IDs and local paths;
- `image_downloaded=true`;
- safe relative paths contained beneath the supplied root;
- file existence, byte count, and SHA-256;
- duplicate file hashes;
- image decoding, detected format, dimensions, and media type.

The report records per-image dimensions and detected metadata. It does not establish the authenticity of the institution's provenance statement or assess visual quality.

## Image-space feature extraction

`painting-reference-analyze` first requires the full integrity check to pass. It then converts each image to grayscale, downsizes its longest side to at most 256 pixels using Pillow LANCZOS, and computes:
- mean and standard deviation of normalized luminance;
- fraction of pixels below a fixed grayscale threshold of 0.5;
- adjacent-pixel edge density using an absolute grayscale difference threshold of 24/255;
- a 4-by-4 grid of local dark-pixel occupancy;
- standard deviation of the 4-by-4 grid's mean luminance values.

The output carries feature-version, source-file, image-size, resampling, and threshold metadata. The settings are fixed for version 0.1 so runs can be compared under the same implementation.

## Interpretation limits

These features are descriptive pixel statistics. They do not identify motifs, distinguish brushwork from image compression or paper texture, infer depth or composition semantics, measure authenticity, or score artistic quality. Thresholds and resizing affect results. They must not be presented as human observations or as labels for the annotation schema.

The current four-image starter set is small and non-representative. All records remain `metadata_only` and `evaluation_split=unassigned`; no human ratings, train/validation/test split, or benchmark is created by this work.

## Commands

```bash
python -m pip install -e .
painting-reference-verify
painting-reference-analyze --output reports/reference-image-features-v0.1.json
```

The feature report is generated output and should be treated as an analysis artifact, not manually edited source data.

## Tests

Unit tests use temporary synthetic PNG images to check successful verification, checksum/size mismatch detection, path traversal rejection, deterministic feature extraction, bounded output values, and grid-size validation. Hosted CI additionally runs both commands against the four committed Met images. Hosted Actions run 282 passed all 86 unit tests on Python 3.11. The integrity command verified all four acquired JPEGs with no errors. Their decoded dimensions are 457×1200, 1200×900, 471×1200, and 483×1200. The image-space analysis command completed for all four. Run: https://github.com/yvsoucom/painting/actions/runs/49129402042. The JSON feature report was generated in the ephemeral CI workspace and was not committed as a dataset annotation.
