# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Integrity checks and descriptive image-space features for reference images.

Measurements are reproducible pixel statistics, not semantic labels or aesthetic scores.
"""
from __future__ import annotations

import hashlib
import math
from pathlib import Path
from typing import Any

from PIL import Image, UnidentifiedImageError


def verify_reference_manifest(manifest: dict[str, Any], root: Path = Path(".")) -> dict[str, Any]:
    if not isinstance(manifest, dict) or not isinstance(manifest.get("items"), list) or not manifest["items"]:
        raise ValueError("manifest must contain a non-empty items array")
    seen_ids: set[str] = set()
    seen_paths: set[str] = set()
    seen_hashes: dict[str, str] = {}
    results = []
    errors = []
    for index, item in enumerate(manifest["items"]):
        prefix = f"items[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix} must be an object")
            continue
        reference_id = item.get("id")
        path_value = item.get("local_path")
        if not isinstance(reference_id, str) or not reference_id:
            errors.append(f"{prefix}.id must be a non-empty string")
            continue
        if reference_id in seen_ids:
            errors.append(f"{reference_id}: duplicate reference id")
        seen_ids.add(reference_id)
        if item.get("image_downloaded") is not True:
            errors.append(f"{reference_id}: image_downloaded must be true")
        if not isinstance(path_value, str) or not path_value:
            errors.append(f"{reference_id}: missing local_path")
            continue
        if path_value in seen_paths:
            errors.append(f"{reference_id}: duplicate local_path")
        seen_paths.add(path_value)
        path = Path(path_value)
        if path.is_absolute() or ".." in path.parts:
            errors.append(f"{reference_id}: local_path must stay within the supplied root")
            continue
        target = Path(root) / path
        if not target.is_file():
            errors.append(f"{reference_id}: image file missing: {path_value}")
            continue
        data = target.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if item.get("sha256") != digest:
            errors.append(f"{reference_id}: SHA-256 mismatch")
        if item.get("byte_size") != len(data):
            errors.append(f"{reference_id}: byte_size mismatch")
        if digest in seen_hashes:
            errors.append(f"{reference_id}: duplicate image bytes also used by {seen_hashes[digest]}")
        seen_hashes[digest] = reference_id
        try:
            with Image.open(target) as image:
                detected_format = image.format
                dimensions = list(image.size)
                image.verify()
            with Image.open(target) as image:
                image.load()
                media_type = Image.MIME.get(image.format)
        except (OSError, UnidentifiedImageError, ValueError) as exc:
            errors.append(f"{reference_id}: unreadable image: {exc}")
            continue
        if item.get("media_type") != media_type:
            errors.append(f"{reference_id}: media_type mismatch (manifest={item.get('media_type')}, detected={media_type})")
        results.append({
            "reference_id": reference_id,
            "path": path_value,
            "sha256": digest,
            "byte_size": len(data),
            "media_type": media_type,
            "format": detected_format,
            "width": dimensions[0],
            "height": dimensions[1],
        })
    return {
        "integrity_version": "0.1",
        "item_count": len(manifest["items"]),
        "verified_count": len(results),
        "valid": not errors and len(results) == len(manifest["items"]),
        "items": results,
        "errors": errors,
        "limitations": ["Checks file identity, decodability, dimensions, and declared metadata only; it does not assess provenance authenticity or visual quality."],
    }


def _mean(values: list[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def analyze_reference_image(path: Path, reference_id: str, grid_size: int = 4) -> dict[str, Any]:
    """Extract deterministic luminance, threshold occupancy, edge and grid features."""
    if not 1 <= grid_size <= 16:
        raise ValueError("grid_size must be between 1 and 16")
    with Image.open(path) as source:
        image = source.convert("L")
        original_size = list(image.size)
        image.thumbnail((256, 256), Image.Resampling.LANCZOS)
        width, height = image.size
        pixels = list(image.tobytes())
    values = [p / 255.0 for p in pixels]
    dark = [v < 0.5 for v in values]
    grid = []
    block_means = []
    for row in range(grid_size):
        row_values = []
        y0, y1 = row * height // grid_size, (row + 1) * height // grid_size
        for col in range(grid_size):
            x0, x1 = col * width // grid_size, (col + 1) * width // grid_size
            block = [pixels[y * width + x] / 255.0 for y in range(y0, y1) for x in range(x0, x1)]
            occupancy = sum(v < 0.5 for v in block) / len(block) if block else 0.0
            row_values.append(round(occupancy, 6))
            block_means.append(_mean(block))
        grid.append(row_values)
    gradients = []
    for y in range(height):
        for x in range(width):
            index = y * width + x
            if x + 1 < width:
                gradients.append(abs(pixels[index] - pixels[index + 1]))
            if y + 1 < height:
                gradients.append(abs(pixels[index] - pixels[index + width]))
    edge_density = sum(g >= 24 for g in gradients) / len(gradients) if gradients else 0.0
    mean_luminance = _mean(values)
    variance = _mean([(v - mean_luminance) ** 2 for v in values])
    block_mean = _mean(block_means)
    block_variance = _mean([(v - block_mean) ** 2 for v in block_means])
    return {
        "feature_version": "0.1",
        "reference_id": reference_id,
        "source_file": Path(path).name,
        "image": {"width": original_size[0], "height": original_size[1], "analysis_width": width, "analysis_height": height, "mode": "grayscale", "resampling": "LANCZOS", "maximum_analysis_side": 256},
        "luminance": {"mean_0_1": round(mean_luminance, 6), "stddev_0_1": round(math.sqrt(variance), 6)},
        "thresholded_dark_occupancy": {"threshold": "grayscale < 0.5", "ratio": round(sum(dark) / len(dark), 6)},
        "edge_density": {"adjacent_pixel_difference_threshold_0_255": 24, "ratio": round(edge_density, 6)},
        "coarse_dark_occupancy_grid": {"rows": grid_size, "columns": grid_size, "values": grid},
        "coarse_tonal_variation": {"grid_mean_luminance_stddev": round(math.sqrt(block_variance), 6)},
        "interpretation_limits": [
            "Features are image-space statistics, not object recognition, brushstroke classification, depth, composition quality, authenticity, or aesthetic ratings.",
            "Threshold and resize choices affect values; compare only under the same feature version and settings.",
            "No human annotations or semantic labels are inferred."
        ],
    }
