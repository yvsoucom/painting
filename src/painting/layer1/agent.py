# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Layer 1 deterministic baseline for authoring simple landscape scores.

This fixed-rule agent is an experimental baseline, not an autonomous AGI agent.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from painting.layer2.psr import validate_score
from painting.layer3.svg import InterpretationResult, SvgInterpreter
from painting.layer3.scene_graph import SceneGraphInterpreter


class NotationGapError(ValueError):
    """Raised when the task requires concepts outside this baseline's PSR coverage."""

    def __init__(self, unsupported_elements: list[str]):
        self.unsupported_elements = unsupported_elements
        self.proposals = [
            {
                "proposal": "extend-psr-role-and-composition",
                "element": element,
                "status": "proposed_not_validated",
                "reason": "The current fixed-rule authoring strategy has no validated composition rule for this element.",
            }
            for element in unsupported_elements
        ]
        super().__init__("unsupported task elements: " + ", ".join(unsupported_elements))


@dataclass(frozen=True)
class AgentRunResult:
    task_analysis: dict[str, Any]
    notation_system: str
    score: dict[str, Any]
    interpretation: InterpretationResult
    decisions: tuple[dict[str, Any], ...]


class RuleBasedLandscapeAgent:
    """A transparent fixed-rule Layer 1 baseline for a small landscape task."""

    supported_elements = {"mountain", "water", "tree", "sun"}

    def __init__(self, interpreters: list[Any] | None = None):
        self.interpreters = interpreters or [SvgInterpreter(), SceneGraphInterpreter()]

    def analyze_task(self, task: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(task, dict):
            raise ValueError("task must be an object")
        if task.get("task_version") != "0.1":
            raise ValueError("task_version must be '0.1'")
        if not isinstance(task.get("title"), str) or not task["title"].strip():
            raise ValueError("task title must be a non-empty string")
        canvas = task.get("canvas")
        if not isinstance(canvas, dict) or set(canvas) != {"width", "height", "background"}:
            raise ValueError("task canvas must contain width, height, and background")
        elements = task.get("elements")
        if not isinstance(elements, list) or not elements or not all(isinstance(x, str) for x in elements):
            raise ValueError("elements must be a non-empty array of strings")
        output_format = task.get("output_format", "svg")
        if not isinstance(output_format, str) or output_format not in {"svg", "scene_graph_json"}:
            raise ValueError("output_format must be svg or scene_graph_json")
        unsupported = sorted(set(elements) - self.supported_elements)
        if unsupported:
            raise NotationGapError(unsupported)
        return {
            "goal": task["title"],
            "elements": list(elements),
            "layout": task.get("layout", "mountains_over_water"),
            "notation_candidates": ["PSR 0.1"],
            "unsupported_elements": [],
            "output_format": output_format,
        }

    def _author_score(self, task: dict[str, Any], analysis: dict[str, Any]) -> dict[str, Any]:
        width, height = task["canvas"]["width"], task["canvas"]["height"]
        operations: list[dict[str, Any]] = []
        elements = set(analysis["elements"])
        if analysis["layout"] != "mountains_over_water":
            raise NotationGapError([f"layout:{analysis['layout']}"])
        if "mountain" in elements:
            operations.extend([
                {"id":"far-mountain","role":"mountain","primitive":"polygon","geometry":{"points":[[.05,.42],[.24,.12],[.39,.39],[.54,.16],[.76,.43],[.95,.30],[.95,.64],[.05,.64]]},"style":{"stroke":"#555B5B","stroke_width":2,"fill":"#D9D7CD","opacity":.72}},
                {"id":"near-ridge","role":"mountain","primitive":"polyline","geometry":{"points":[[0,.74],[.17,.58],[.31,.70],[.49,.54],[.68,.72],[.84,.59],[1,.72]]},"style":{"stroke":"#454B4B","stroke_width":3,"fill":None,"opacity":.95}},
            ])
        if "water" in elements:
            operations.append({"id":"water","role":"water","primitive":"polygon","geometry":{"points":[[0,.67],[1,.67],[1,1],[0,1]]},"style":{"stroke":"#777F80","stroke_width":1,"fill":"#D7E0DE","opacity":.9}})
        if "sun" in elements:
            operations.append({"id":"sun","role":"sun","primitive":"ellipse","geometry":{"x":.72,"y":.12,"width":.09,"height":.09},"style":{"stroke":"#B99D70","stroke_width":1,"fill":"#E8D6AE","opacity":.85}})
        if "tree" in elements:
            operations.append({"id":"shore-tree","role":"tree","primitive":"polyline","geometry":{"points":[[.13,.74],[.13,.54],[.08,.60],[.13,.54],[.18,.59],[.13,.54],[.10,.49],[.13,.54],[.16,.48]]},"style":{"stroke":"#414A43","stroke_width":3,"fill":None,"opacity":1}})
        return {
            "psr_version": "0.1",
            "title": task["title"],
            "description": task.get("description", "Authored by the fixed-rule Layer 1 baseline."),
            "canvas": {"width": width, "height": height, "background": task["canvas"]["background"]},
            "operations": operations,
        }

    def run(self, task: dict[str, Any]) -> AgentRunResult:
        analysis = self.analyze_task(task)
        score = self._author_score(task, analysis)
        validate_score(score)
        desired_media_type = {
            "svg": "image/svg+xml",
            "scene_graph_json": "application/json",
        }[analysis["output_format"]]
        selected = None
        for interpreter in self.interpreters:
            capability = interpreter.describe_capability()
            if (
                capability["input_notation"] == "PSR"
                and "0.1" in capability["input_versions"]
                and capability["output_media_type"] == desired_media_type
            ):
                selected = interpreter
                break
        if selected is None:
            raise RuntimeError("no registered Layer 3 interpreter supports PSR 0.1")
        interpretation = selected.interpret(score)
        decisions = (
            {"step":"task_analysis","result":"accepted","basis":"fixed supported-element set"},
            {"step":"notation_selection","result":"PSR 0.1","basis":"task fits the current landscape profile"},
            {"step":"notation_instance_authoring","result":"validated","operation_count":len(score["operations"])},
            {"step":"implementation_selection","result":selected.capability_id,"basis":"capability contract matches PSR 0.1"},
            {"step":"interpretation","result":"completed","trace_count":len(interpretation.trace)},
        )
        return AgentRunResult(
            task_analysis=analysis,
            notation_system="PSR 0.1",
            score=score,
            interpretation=interpretation,
            decisions=decisions,
        )
