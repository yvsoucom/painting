# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Layer 3 semantic scene-graph projection for PSR 0.1."""
from __future__ import annotations

import json
from typing import Any

from painting.layer2.psr import validate_score
from .svg import InterpretationResult


class SceneGraphInterpreter:
    """Deterministic interpreter that exposes PSR operations as a scene graph."""

    capability_id = "painting.scene_graph.reference"
    capability_version = "0.1.0"

    def describe_capability(self) -> dict[str, Any]:
        return {
            "capability_id": self.capability_id,
            "version": self.capability_version,
            "input_notation": "PSR",
            "input_versions": ["0.1"],
            "output_media_type": "application/json",
            "deterministic": True,
            "supported_primitives": ["polyline", "polygon", "ellipse", "rect"],
            "limitations": [
                "projects score operations without inferring new semantics",
                "does not render pixels or assess aesthetic quality",
            ],
        }

    def interpret(self, score: dict[str, Any]) -> InterpretationResult:
        validate_score(score)
        graph = {
            "scene_graph_version": "0.1",
            "title": score["title"],
            "canvas": score["canvas"],
            "objects": [
                {
                    "sequence": index,
                    "id": op["id"],
                    "role": op["role"],
                    "primitive": op["primitive"],
                    "geometry": op["geometry"],
                    "style": op["style"],
                }
                for index, op in enumerate(score["operations"])
            ],
        }
        trace = tuple(
            {
                "sequence": index,
                "operation_id": op["id"],
                "role": op["role"],
                "primitive": op["primitive"],
                "status": "projected",
            }
            for index, op in enumerate(score["operations"])
        )
        return InterpretationResult(
            output=json.dumps(graph, ensure_ascii=False, indent=2) + "\n",
            trace=trace,
            capability_id=self.capability_id,
        )
