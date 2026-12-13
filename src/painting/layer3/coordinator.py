# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Multi-resource Layer 3 execution with per-resource provenance and failure isolation."""
from __future__ import annotations

from typing import Any

from painting.layer2.psr import validate_score
from .registry import CapabilityRegistry, CapabilityNotFoundError, CapabilityRegistryError


MEDIA_TYPES = {
    "svg": "image/svg+xml",
    "scene_graph_json": "application/json",
}


class MultiResourceCoordinator:
    """Execute one unchanged PSR score through multiple requested capabilities."""

    def __init__(self, registry: CapabilityRegistry):
        self.registry = registry

    def execute(self, score: dict[str, Any], requirements: list[dict[str, str]]) -> dict[str, Any]:
        validate_score(score)
        if not isinstance(requirements, list) or not requirements:
            raise ValueError("requirements must be a non-empty list")
        primitive_set = {operation["primitive"] for operation in score["operations"]}
        results = []
        for index, requirement in enumerate(requirements):
            name = requirement.get("name", f"output-{index + 1}")
            media_type = requirement.get("output_media_type")
            record = {
                "name": name,
                "output_media_type": media_type,
                "status": "failed",
                "capability_id": None,
                "capability_version": None,
                "output": None,
                "trace": [],
                "error": None,
            }
            try:
                if not isinstance(media_type, str) or not media_type:
                    raise ValueError("output_media_type must be a non-empty string")
                interpreter = self.registry.select(
                    notation="PSR",
                    notation_version=score["psr_version"],
                    output_media_type=media_type,
                    required_primitives=primitive_set,
                )
                contract = interpreter.describe_capability()
                interpreted = interpreter.interpret(score)
                record.update({
                    "status": "completed",
                    "capability_id": contract["capability_id"],
                    "capability_version": contract["version"],
                    "output": interpreted.output,
                    "trace": list(interpreted.trace),
                })
            except Exception as exc:
                record["error"] = {
                    "type": type(exc).__name__,
                    "message": str(exc),
                }
            results.append(record)
        completed = sum(item["status"] == "completed" for item in results)
        status = "completed" if completed == len(results) else ("partial" if completed else "failed")
        return {
            "status": status,
            "notation": {"name": "PSR", "version": score["psr_version"]},
            "score_title": score["title"],
            "score_operation_count": len(score["operations"]),
            "results": results,
            "provenance": [
                {
                    "requirement": item["name"],
                    "capability_id": item["capability_id"],
                    "capability_version": item["capability_version"],
                    "status": item["status"],
                }
                for item in results
            ],
        }
