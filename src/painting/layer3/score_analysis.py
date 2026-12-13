# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Deterministic structural feature analysis for PSR 0.2 scores.

These are notation-derived measurements and proxies, not aesthetic judgments
or pixel-level measurements of the rendered image.
"""
from __future__ import annotations
import math
from collections import Counter
from typing import Any
from painting.layer2.psr_v0_2 import validate_score_v0_2


def _bounds(operation: dict[str, Any]) -> tuple[float, float, float, float]:
    primitive, geometry = operation["primitive"], operation["geometry"]
    if primitive in {"polyline", "polygon", "brush_stroke"}:
        xs = [point[0] for point in geometry["points"]]
        ys = [point[1] for point in geometry["points"]]
        return min(xs), min(ys), max(xs), max(ys)
    x, y = geometry["x"], geometry["y"]
    return x, y, x + geometry["width"], y + geometry["height"]


def analyze_score_v0_2(score: dict[str, Any]) -> dict[str, Any]:
    """Return reproducible notation-derived features and labelled proxies."""
    validate_score_v0_2(score)
    width, height = score["canvas"]["width"], score["canvas"]["height"]
    roles, primitives = Counter(), Counter()
    role_points, role_sequences = {}, {}
    brush_lengths, brush_pressures = [], []
    ink_proxy = polygon_area_proxy = 0.0

    for sequence, op in enumerate(score["operations"]):
        role, primitive = op["role"], op["primitive"]
        geometry, style = op["geometry"], op["style"]
        roles[role] += 1
        primitives[primitive] += 1
        role_sequences.setdefault(role, []).append(sequence)
        x0, y0, x1, y1 = _bounds(op)
        role_points.setdefault(role, []).extend([(x0, y0), (x1, y1)])

        if primitive == "brush_stroke":
            points, pressure = geometry["points"], geometry["pressure"]
            brush_pressures.extend(pressure)
            length_total = 0.0
            for i in range(len(points) - 1):
                dx = (points[i + 1][0] - points[i][0]) * width
                dy = (points[i + 1][1] - points[i][1]) * height
                segment = math.hypot(dx, dy)
                length_total += segment
                mean_p = (pressure[i] + pressure[i + 1]) / 2
                ink_proxy += segment * style["stroke_width"] * mean_p * style["opacity"]
            brush_lengths.append(length_total)
        elif primitive == "polygon" and style["fill"] is not None:
            pts = geometry["points"]
            twice = sum(
                pts[i][0] * pts[(i + 1) % len(pts)][1]
                - pts[(i + 1) % len(pts)][0] * pts[i][1]
                for i in range(len(pts))
            )
            polygon_area_proxy += abs(twice) / 2 * width * height * style["opacity"]

    spatial = {}
    for role, points in sorted(role_points.items()):
        xs, ys = [p[0] for p in points], [p[1] for p in points]
        spatial[role] = {
            "bbox_normalized": [round(min(xs), 6), round(min(ys), 6), round(max(xs), 6), round(max(ys), 6)],
            "bbox_center_normalized": [round((min(xs)+max(xs))/2, 6), round((min(ys)+max(ys))/2, 6)],
            "operation_sequences": role_sequences[role],
        }

    mean_p = sum(brush_pressures) / len(brush_pressures) if brush_pressures else 0.0
    variance = sum((p - mean_p) ** 2 for p in brush_pressures) / len(brush_pressures) if brush_pressures else 0.0
    return {
        "analysis_version": "0.1",
        "notation": {"name": "PSR", "version": "0.2"},
        "canvas": {"width": width, "height": height},
        "operation_count": len(score["operations"]),
        "role_counts": dict(sorted(roles.items())),
        "primitive_counts": dict(sorted(primitives.items())),
        "role_spatial_bounds": spatial,
        "brushwork": {
            "stroke_count": len(brush_lengths),
            "sample_count": len(brush_pressures),
            "centerline_length_px": round(sum(brush_lengths), 6),
            "mean_pressure": round(mean_p, 6),
            "pressure_stddev": round(math.sqrt(variance), 6),
            "estimated_ink_footprint_px2_proxy": round(ink_proxy, 6),
        },
        "filled_polygon_area_px2_proxy": round(polygon_area_proxy, 6),
        "interpretation_limits": [
            "Spatial bounds derive from notation coordinates, not image segmentation.",
            "Role bounds are descriptive geometry, not inferred depth or perspective.",
            "Ink footprint and filled area are uncalibrated proxies; overlapping regions are not subtracted.",
            "No aesthetic quality, historical authenticity, semantic correctness, or perceptual similarity is measured.",
        ],
    }
