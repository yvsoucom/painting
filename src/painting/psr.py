"""PSR 0.1 validation and deterministic SVG interpretation.

This is a deliberately limited reference interpreter, not a complete
traditional Chinese painting simulator.
"""
from __future__ import annotations

import json
import math
import re
from pathlib import Path
from typing import Any

HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")
ROLES = {"mountain", "water", "tree", "rock", "dwelling", "path", "boat", "cloud", "ground", "other"}
PRIMITIVES = {"polyline", "polygon", "ellipse", "rect"}


class PSRValidationError(ValueError):
    """Raised when a PSR document violates the 0.1 profile."""


def _number(value: Any, name: str, minimum: float, maximum: float, *, exclusive_min: bool = False) -> None:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or (isinstance(value, float) and not math.isfinite(value)):
        raise PSRValidationError(f"{name} must be a finite number")
    if (value <= minimum if exclusive_min else value < minimum) or value > maximum:
        op = ">" if exclusive_min else ">="
        raise PSRValidationError(f"{name} must be {op} {minimum} and <= {maximum}")


def _color(value: Any, name: str, nullable: bool = False) -> None:
    if nullable and value is None:
        return
    if not isinstance(value, str) or not HEX.fullmatch(value):
        raise PSRValidationError(f"{name} must be a six-digit hex color")


def validate_score(score: Any) -> dict[str, Any]:
    """Validate the supported PSR 0.1 subset and return the original mapping."""
    if not isinstance(score, dict):
        raise PSRValidationError("score must be a JSON object")
    allowed = {"psr_version", "title", "description", "canvas", "operations"}
    extra = set(score) - allowed
    if extra:
        raise PSRValidationError(f"unsupported top-level fields: {sorted(extra)}")
    if score.get("psr_version") != "0.1":
        raise PSRValidationError("psr_version must be '0.1'")
    if not isinstance(score.get("title"), str) or not score["title"].strip():
        raise PSRValidationError("title must be a non-empty string")
    if "description" in score and not isinstance(score["description"], str):
        raise PSRValidationError("description must be a string")

    canvas = score.get("canvas")
    if not isinstance(canvas, dict) or set(canvas) != {"width", "height", "background"}:
        raise PSRValidationError("canvas must contain exactly width, height, and background")
    for dim in ("width", "height"):
        value = canvas[dim]
        if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 4096:
            raise PSRValidationError(f"canvas.{dim} must be an integer from 1 to 4096")
    _color(canvas["background"], "canvas.background")

    operations = score.get("operations")
    if not isinstance(operations, list) or not operations:
        raise PSRValidationError("operations must be a non-empty array")
    seen: set[str] = set()
    for index, op in enumerate(operations):
        prefix = f"operations[{index}]"
        if not isinstance(op, dict):
            raise PSRValidationError(f"{prefix} must be an object")
        if set(op) != {"id", "role", "primitive", "geometry", "style"}:
            raise PSRValidationError(f"{prefix} must contain exactly id, role, primitive, geometry, style")
        identifier = op["id"]
        if not isinstance(identifier, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", identifier):
            raise PSRValidationError(f"{prefix}.id is invalid")
        if identifier in seen:
            raise PSRValidationError(f"duplicate operation id: {identifier}")
        seen.add(identifier)
        if not isinstance(op["role"], str) or op["role"] not in ROLES:
            raise PSRValidationError(f"{prefix}.role is unsupported")
        primitive = op["primitive"]
        if not isinstance(primitive, str) or primitive not in PRIMITIVES:
            raise PSRValidationError(f"{prefix}.primitive is unsupported")
        geometry = op["geometry"]
        if not isinstance(geometry, dict):
            raise PSRValidationError(f"{prefix}.geometry must be an object")
        if primitive in {"polyline", "polygon"}:
            if set(geometry) != {"points"} or not isinstance(geometry["points"], list):
                raise PSRValidationError(f"{prefix}.geometry for {primitive} requires points")
            min_points = 2 if primitive == "polyline" else 3
            if len(geometry["points"]) < min_points:
                raise PSRValidationError(f"{prefix} {primitive} requires at least {min_points} points")
            for point_index, point in enumerate(geometry["points"]):
                if not isinstance(point, list) or len(point) != 2:
                    raise PSRValidationError(f"{prefix}.geometry.points[{point_index}] must be [x, y]")
                for axis, value in zip(("x", "y"), point):
                    _number(value, f"{prefix}.geometry.points[{point_index}].{axis}", 0, 1)
        else:
            if set(geometry) != {"x", "y", "width", "height"}:
                raise PSRValidationError(f"{prefix}.geometry for {primitive} requires x, y, width, height")
            _number(geometry["x"], f"{prefix}.geometry.x", 0, 1)
            _number(geometry["y"], f"{prefix}.geometry.y", 0, 1)
            _number(geometry["width"], f"{prefix}.geometry.width", 0, 1, exclusive_min=True)
            _number(geometry["height"], f"{prefix}.geometry.height", 0, 1, exclusive_min=True)
            if geometry["x"] + geometry["width"] > 1 or geometry["y"] + geometry["height"] > 1:
                raise PSRValidationError(f"{prefix}.geometry exceeds normalized canvas bounds")
        style = op["style"]
        if not isinstance(style, dict) or set(style) != {"stroke", "stroke_width", "fill", "opacity"}:
            raise PSRValidationError(f"{prefix}.style must contain stroke, stroke_width, fill, opacity")
        _color(style["stroke"], f"{prefix}.style.stroke")
        _number(style["stroke_width"], f"{prefix}.style.stroke_width", 0, 64)
        _color(style["fill"], f"{prefix}.style.fill", nullable=True)
        _number(style["opacity"], f"{prefix}.style.opacity", 0, 1)
        if primitive == "polyline" and style["fill"] is not None:
            raise PSRValidationError(f"{prefix}: polyline fill must be null")
    return score


def load_score(path: str | Path) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as stream:
        return validate_score(json.load(stream))


def render_svg(score: dict[str, Any]) -> str:
    """Interpret a validated score as deterministic SVG; operations execute in list order."""
    validate_score(score)
    width, height = score["canvas"]["width"], score["canvas"]["height"]
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        f'<rect width="{width}" height="{height}" fill="{score["canvas"]["background"]}"/>',
    ]
    for op in score["operations"]:
        style = op["style"]
        stroke = style["stroke"]
        fill = style["fill"] if style["fill"] is not None else "none"
        common = f'data-id="{op["id"]}" data-role="{op["role"]}" stroke="{stroke}" stroke-width="{style["stroke_width"]}" fill="{fill}" opacity="{style["opacity"]}"'
        geom = op["geometry"]
        if op["primitive"] in {"polyline", "polygon"}:
            points = " ".join(f"{x * width:.3f},{y * height:.3f}" for x, y in geom["points"])
            tag = op["primitive"]
            lines.append(f'<{tag} {common} points="{points}"/>')
        else:
            x, y = geom["x"] * width, geom["y"] * height
            w, h = geom["width"] * width, geom["height"] * height
            if op["primitive"] == "ellipse":
                lines.append(f'<ellipse {common} cx="{x + w / 2:.3f}" cy="{y + h / 2:.3f}" rx="{w / 2:.3f}" ry="{h / 2:.3f}"/>')
            else:
                lines.append(f'<rect {common} x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}"/>')
    lines.append("</svg>")
    return "\n".join(lines) + "\n"
