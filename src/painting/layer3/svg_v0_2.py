# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Deterministic PSR 0.2 SVG interpreter with pressure-varying brush strokes."""
from __future__ import annotations

import math
from typing import Any

from painting.layer2.psr_v0_2 import validate_score_v0_2
from .svg import InterpretationResult


class BrushStrokeSvgInterpreter:
    """Reference interpreter for PSR 0.2 geometric and brush-stroke operations."""

    capability_id = "painting.svg.brush-stroke"
    capability_version = "0.2.0"

    def describe_capability(self) -> dict[str, Any]:
        return {
            "capability_id": self.capability_id,
            "version": self.capability_version,
            "input_notation": "PSR",
            "input_versions": ["0.2"],
            "output_media_type": "image/svg+xml",
            "deterministic": True,
            "supported_primitives": ["polyline", "polygon", "ellipse", "rect", "brush_stroke"],
            "limitations": [
                "pressure is sampled only at supplied points; no physical brush dynamics",
                "no ink diffusion, paper texture, bristle bundle, or historical-style simulation",
                "self-intersecting brush outlines are not specially resolved",
            ],
        }

    @staticmethod
    def _brush_outline(points: list[list[float]], pressure: list[float],
                       width: int, height: int, base_width: float) -> str:
        coordinates = [(x * width, y * height) for x, y in points]
        left, right = [], []
        for index, (x, y) in enumerate(coordinates):
            if index == 0:
                dx, dy = coordinates[1][0] - x, coordinates[1][1] - y
            elif index == len(coordinates) - 1:
                dx, dy = x - coordinates[index - 1][0], y - coordinates[index - 1][1]
            else:
                dx = coordinates[index + 1][0] - coordinates[index - 1][0]
                dy = coordinates[index + 1][1] - coordinates[index - 1][1]
            length = math.hypot(dx, dy)
            if length == 0:
                raise ValueError("consecutive brush_stroke points must be distinct")
            nx, ny = -dy / length, dx / length
            radius = base_width * pressure[index] / 2
            left.append((x + nx * radius, y + ny * radius))
            right.append((x - nx * radius, y - ny * radius))
        outline = left + list(reversed(right))
        return " ".join(f"{x:.3f},{y:.3f}" for x, y in outline)

    def interpret(self, score: dict[str, Any]) -> InterpretationResult:
        validate_score_v0_2(score)
        width, height = score["canvas"]["width"], score["canvas"]["height"]
        lines = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
            f'<rect width="{width}" height="{height}" fill="{score["canvas"]["background"]}"/>',
        ]
        trace = []
        for index, operation in enumerate(score["operations"]):
            style = operation["style"]
            geometry = operation["geometry"]
            primitive = operation["primitive"]
            common = (
                f'data-id="{operation["id"]}" data-role="{operation["role"]}" '
                f'stroke="{style["stroke"]}" stroke-width="{style["stroke_width"]}" '
                f'fill="{style["fill"] if style["fill"] is not None else "none"}" '
                f'opacity="{style["opacity"]}"'
            )
            if primitive == "brush_stroke":
                points = self._brush_outline(
                    geometry["points"], geometry["pressure"], width, height,
                    style["stroke_width"],
                )
                lines.append(
                    f'<polygon data-id="{operation["id"]}" data-role="{operation["role"]}" '
                    f'points="{points}" fill="{style["stroke"]}" stroke="none" '
                    f'opacity="{style["opacity"]}"/>'
                )
            elif primitive in {"polyline", "polygon"}:
                points = " ".join(f"{x * width:.3f},{y * height:.3f}" for x, y in geometry["points"])
                lines.append(f'<{primitive} {common} points="{points}"/>')
            else:
                x, y = geometry["x"] * width, geometry["y"] * height
                w, h = geometry["width"] * width, geometry["height"] * height
                if primitive == "ellipse":
                    lines.append(f'<ellipse {common} cx="{x + w / 2:.3f}" cy="{y + h / 2:.3f}" rx="{w / 2:.3f}" ry="{h / 2:.3f}"/>')
                else:
                    lines.append(f'<rect {common} x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}"/>')
            trace.append({
                "sequence": index,
                "operation_id": operation["id"],
                "role": operation["role"],
                "primitive": primitive,
                "status": "rendered",
            })
        lines.append("</svg>")
        return InterpretationResult(
            output="\n".join(lines) + "\n",
            trace=tuple(trace),
            capability_id=self.capability_id,
        )
