# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Isolated PSR 0.2 profile validation; PSR 0.1 remains unchanged."""
from __future__ import annotations

from copy import deepcopy
import math
from typing import Any

from painting.layer2.psr import PSRValidationError, validate_score


def validate_brush_stroke_operation(operation: Any, constraints: dict[str, Any] | None = None) -> dict[str, Any]:
    """Validate one pressure-sampled PSR 0.2 brush_stroke operation."""
    limits = constraints or {
        "minimum_points": 2,
        "maximum_points": 4096,
    }
    if not isinstance(operation, dict):
        raise PSRValidationError("operation must be an object")
    if set(operation) != {"id", "role", "primitive", "geometry", "style"}:
        raise PSRValidationError("operation must contain id, role, primitive, geometry, style")
    if not isinstance(operation["id"], str) or not operation["id"].strip():
        raise PSRValidationError("operation id must be a non-empty string")
    if not isinstance(operation["role"], str) or not operation["role"].strip():
        raise PSRValidationError("operation role must be a non-empty string")
    if operation["primitive"] != "brush_stroke":
        raise PSRValidationError("primitive must be brush_stroke")
    geometry = operation["geometry"]
    if not isinstance(geometry, dict) or set(geometry) != {"points", "pressure"}:
        raise PSRValidationError("brush_stroke geometry requires points and pressure")
    points, pressure = geometry["points"], geometry["pressure"]
    if not isinstance(points, list) or not isinstance(pressure, list):
        raise PSRValidationError("points and pressure must be arrays")
    if not limits["minimum_points"] <= len(points) <= limits["maximum_points"]:
        raise PSRValidationError("brush_stroke point count is outside permitted limits")
    if len(points) != len(pressure):
        raise PSRValidationError("pressure count must equal point count")
    previous = None
    for index, point in enumerate(points):
        if not isinstance(point, list) or len(point) != 2:
            raise PSRValidationError(f"points[{index}] must be [x, y]")
        for axis, value in zip(("x", "y"), point):
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not 0 <= value <= 1:
                raise PSRValidationError(f"points[{index}].{axis} must be finite and normalized to [0, 1]")
        if previous == point:
            raise PSRValidationError("consecutive brush_stroke points must be distinct")
        previous = point
    for index, value in enumerate(pressure):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not 0 <= value <= 1:
            raise PSRValidationError(f"pressure[{index}] must be finite and normalized to [0, 1]")
    style = operation["style"]
    if not isinstance(style, dict) or set(style) != {"stroke", "stroke_width", "fill", "opacity"}:
        raise PSRValidationError("style must contain stroke, stroke_width, fill, opacity")
    color = style["stroke"]
    if not isinstance(color, str) or len(color) != 7 or not color.startswith("#"):
        raise PSRValidationError("stroke must be a six-digit hex color")
    try:
        int(color[1:], 16)
    except ValueError as exc:
        raise PSRValidationError("stroke must be a six-digit hex color") from exc
    width = style["stroke_width"]
    if isinstance(width, bool) or not isinstance(width, (int, float)) or not math.isfinite(width) or not 0 < width <= 64:
        raise PSRValidationError("stroke_width must be finite, greater than 0, and no greater than 64")
    if style["fill"] is not None:
        raise PSRValidationError("brush_stroke fill must be null")
    opacity = style["opacity"]
    if isinstance(opacity, bool) or not isinstance(opacity, (int, float)) or not math.isfinite(opacity) or not 0 <= opacity <= 1:
        raise PSRValidationError("opacity must be finite and normalized to [0, 1]")
    return {"valid": True, "primitive": "brush_stroke", "point_count": len(points)}


def validate_score_v0_2(score: Any) -> dict[str, Any]:
    """Validate a PSR 0.2 score, including pressure-sampled brush_stroke operations.

    Existing PSR 0.1 operations retain their original validation rules. The
    transformed copy is only used to reuse the stable v0.1 structural checks.
    """
    if not isinstance(score, dict):
        raise PSRValidationError("score must be a JSON object")
    if score.get("psr_version") != "0.2":
        raise PSRValidationError("psr_version must be '0.2'")
    if not isinstance(score.get("operations"), list):
        raise PSRValidationError("operations must be an array")
    legacy_view = deepcopy(score)
    legacy_view["psr_version"] = "0.1"
    for index, operation in enumerate(score["operations"]):
        if isinstance(operation, dict) and operation.get("primitive") == "brush_stroke":
            try:
                validate_brush_stroke_operation(operation)
            except ValueError as exc:
                raise PSRValidationError(f"operations[{index}]: {exc}") from exc
            legacy_view["operations"][index] = {
                **operation,
                "primitive": "polyline",
                "geometry": {"points": operation["geometry"]["points"]},
            }
    try:
        validate_score(legacy_view)
    except PSRValidationError:
        raise
    return score
