# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Layer 1 multi-output planning and coordinated execution."""
from __future__ import annotations

from typing import Any

from painting.layer3.coordinator import MEDIA_TYPES, MultiResourceCoordinator
from painting.layer3.registry import CapabilityRegistry
from painting.layer3.scene_graph import SceneGraphInterpreter
from painting.layer3.svg import SvgInterpreter


def run_multi_output(agent: Any, task: dict[str, Any],
                     output_formats: tuple[str, ...] = ("svg", "scene_graph_json")) -> dict[str, Any]:
    """Author one PSR score, then route it to each requested Layer 3 resource."""
    if not output_formats or len(set(output_formats)) != len(output_formats):
        raise ValueError("output_formats must be non-empty and contain no duplicates")
    unknown = sorted(set(output_formats) - set(MEDIA_TYPES))
    if unknown:
        raise ValueError("unsupported output formats: " + ", ".join(unknown))
    analysis = agent.analyze_task(task)
    score = agent._author_score(task, analysis)
    registry = CapabilityRegistry(agent.interpreters)
    requirements = [
        {"name": output_format, "output_media_type": MEDIA_TYPES[output_format]}
        for output_format in output_formats
    ]
    coordinated = MultiResourceCoordinator(registry).execute(score, requirements)
    return {
        "task_analysis": analysis,
        "notation_system": "PSR 0.1",
        "score": score,
        "coordination": coordinated,
    }
