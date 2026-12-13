# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Layer 3 deterministic SVG interpretation for PSR 0.1."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from painting.layer2.psr import validate_score


@dataclass(frozen=True)
class InterpretationResult:
    """Machine-readable output and trace for one notation interpretation."""
    output: str
    trace: tuple[dict[str, Any], ...]
    capability_id: str


class SvgInterpreter:
    """Deterministic reference interpreter for the PSR 0.1 geometric subset."""

    capability_id = "painting.svg.reference"
    capability_version = "0.1.0"

    def describe_capability(self) -> dict[str, Any]:
        return {
            "capability_id": self.capability_id,
            "version": self.capability_version,
            "input_notation": "PSR",
            "input_versions": ["0.1"],
            "output_media_type": "image/svg+xml",
            "deterministic": True,
            "supported_primitives": ["polyline", "polygon", "ellipse", "rect"],
            "limitations": [
                "semantic roles are labels and do not trigger semantic inference",
                "no brush, ink, paper, or historical-style simulation",
            ],
        }

    def interpret(self, score: dict[str, Any]) -> InterpretationResult:
        """Validate and interpret a score, returning SVG plus a per-operation trace."""
        validate_score(score)
        width, height = score["canvas"]["width"], score["canvas"]["height"]
        lines = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
            f'<rect width="{width}" height="{height}" fill="{score["canvas"]["background"]}"/>',
        ]
        trace: list[dict[str, Any]] = []
        for index, op in enumerate(score["operations"]):
            style = op["style"]
            stroke = style["stroke"]
            fill = style["fill"] if style["fill"] is not None else "none"
            common = f'data-id="{op["id"]}" data-role="{op["role"]}" stroke="{stroke}" stroke-width="{style["stroke_width"]}" fill="{fill}" opacity="{style["opacity"]}"'
            geom = op["geometry"]
            primitive = op["primitive"]
            if primitive in {"polyline", "polygon"}:
                points = " ".join(f"{x * width:.3f},{y * height:.3f}" for x, y in geom["points"])
                lines.append(f'<{primitive} {common} points="{points}"/>')
            else:
                x, y = geom["x"] * width, geom["y"] * height
                w, h = geom["width"] * width, geom["height"] * height
                if primitive == "ellipse":
                    lines.append(f'<ellipse {common} cx="{x + w / 2:.3f}" cy="{y + h / 2:.3f}" rx="{w / 2:.3f}" ry="{h / 2:.3f}"/>')
                else:
                    lines.append(f'<rect {common} x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}"/>')
            trace.append({
                "sequence": index,
                "operation_id": op["id"],
                "role": op["role"],
                "primitive": primitive,
                "status": "rendered",
            })
        lines.append("</svg>")
        return InterpretationResult(
            output="\n".join(lines) + "\n",
            trace=tuple(trace),
            capability_id=self.capability_id,
        )


def render_svg(score: dict[str, Any]) -> str:
    """Compatibility helper returning only SVG text."""
    return SvgInterpreter().interpret(score).output
