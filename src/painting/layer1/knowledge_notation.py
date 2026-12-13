# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Read-only mapping from provenance-aware painting knowledge to PSR capabilities.

The capability map is deliberately explicit and conservative. A partial match
means PSR can encode a low-level proxy, not the full artistic concept.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


class KnowledgeNotationError(ValueError):
    """Invalid knowledge resource or capability contract."""


# These are engineering mappings to current PSR affordances, not art-historical
# assertions. "partial" is used whenever the notation only stores a proxy.
CAPABILITY_MAP: dict[str, dict[str, Any]] = {
    "composition_and_spatial_relations": {
        "status": "partial",
        "psr_versions": ["0.1", "0.2"],
        "features": ["normalized geometry", "ordered operations"],
        "limitation": "No explicit compositional-relation vocabulary or semantic layout constraints.",
    },
    "visual_elements_and_part_whole_relations": {
        "status": "partial",
        "psr_versions": ["0.1", "0.2"],
        "features": ["operation roles", "primitive geometry"],
        "limitation": "Roles label operations but do not define object identity, part-whole graphs, or domain semantics.",
    },
    "overlap_and_occlusion": {
        "status": "partial",
        "psr_versions": ["0.1", "0.2"],
        "features": ["ordered operations"],
        "limitation": "Painter order can imply layering, but explicit occlusion relations and visibility reasoning are absent.",
    },
    "scale_and_depth_cues": {
        "status": "partial",
        "psr_versions": ["0.1", "0.2"],
        "features": ["normalized geometry", "canvas coordinates"],
        "limitation": "Relative geometry is representable; depth semantics and perspective constraints are not explicit.",
    },
    "tonal_and_ink_relationships": {
        "status": "partial",
        "psr_versions": ["0.1", "0.2"],
        "features": ["stroke color", "fill", "opacity"],
        "limitation": "Basic color and opacity are stored; ink density, wash gradation, and material response are not modeled.",
    },
    "mark_and_stroke_attributes": {
        "status": "partial",
        "psr_versions": ["0.2"],
        "features": ["brush_stroke points", "per-point pressure", "base width", "opacity"],
        "limitation": "The current interpreter uses a geometric width approximation; rhythm, bristles, ink flow, and material dynamics are absent.",
    },
    "brush_handling_and_stroke_motion": {
        "status": "partial",
        "psr_versions": ["0.2"],
        "features": ["ordered path points", "per-point pressure"],
        "limitation": "No brush orientation, velocity, bristle state, lifting, or physical interaction model.",
    },
    "line_quality_and_pressure": {
        "status": "partial",
        "psr_versions": ["0.2"],
        "features": ["per-point pressure", "base stroke width"],
        "limitation": "Pressure controls a simple width proxy only; it does not encode a complete line-quality vocabulary.",
    },
    "texture_and_surface_marks": {
        "status": "unsupported",
        "psr_versions": [],
        "features": [],
        "limitation": "No dedicated texture or surface-mark model is declared by the current PSR profiles.",
    },
    "ink_wash_and_tonal_gradation": {
        "status": "unsupported",
        "psr_versions": [],
        "features": [],
        "limitation": "No wash field, pigment concentration, or spatial tonal-gradient primitive is declared.",
    },
    "layering_and_order": {
        "status": "partial",
        "psr_versions": ["0.1", "0.2"],
        "features": ["ordered operations", "opacity"],
        "limitation": "Sequential compositing is available, but material-aware drying and layer interaction are not modeled.",
    },
    "paper_and_material_interaction": {
        "status": "unsupported",
        "psr_versions": [],
        "features": [],
        "limitation": "Paper absorbency, wetness, spread, and support response are not represented.",
    },
}

REQUIRED_ENTRY_FIELDS = {
    "knowledge_id", "topic", "statement", "knowledge_type", "source",
    "provider", "date_recorded", "scope", "confidence", "limitations",
    "intended_use",
}


def validate_knowledge_base(resource: Any) -> list[dict[str, Any]]:
    if not isinstance(resource, dict) or not isinstance(resource.get("entries"), list):
        raise KnowledgeNotationError("knowledge resource must be an object with an entries array")
    entries = resource["entries"]
    seen: set[str] = set()
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise KnowledgeNotationError(f"entries[{index}] must be an object")
        missing = sorted(REQUIRED_ENTRY_FIELDS - set(entry))
        if missing:
            raise KnowledgeNotationError(f"entries[{index}] missing required fields: {', '.join(missing)}")
        for field in REQUIRED_ENTRY_FIELDS:
            if not isinstance(entry[field], str) or not entry[field].strip():
                raise KnowledgeNotationError(f"entries[{index}].{field} must be a non-empty string")
        key = entry["knowledge_id"]
        if key in seen:
            raise KnowledgeNotationError(f"duplicate knowledge_id: {key}")
        seen.add(key)
    return entries


def analyze_knowledge_coverage(resource: Any) -> dict[str, Any]:
    entries = validate_knowledge_base(resource)
    results = []
    proposals = []
    counts = {"partial": 0, "unsupported": 0, "unmapped": 0}
    for entry in entries:
        topic = entry["topic"]
        capability = CAPABILITY_MAP.get(topic)
        if capability is None:
            status = "unmapped"
            counts[status] += 1
            result = {
                "knowledge_id": entry["knowledge_id"],
                "topic": topic,
                "statement": entry["statement"],
                "coverage": status,
                "psr_versions": [],
                "features": [],
                "limitation": "No explicit topic-to-PSR capability mapping exists; manual Layer 1 analysis is required.",
                "provenance": {
                    "knowledge_type": entry["knowledge_type"],
                    "source": entry["source"],
                    "provider": entry["provider"],
                    "date_recorded": entry["date_recorded"],
                    "scope": entry["scope"],
                    "confidence": entry["confidence"],
                },
            }
            proposals.append({
                "requirement_id": f"requirement:{entry['knowledge_id']}",
                "knowledge_ids": [entry["knowledge_id"]],
                "topic": topic,
                "reason": result["limitation"],
                "status": "requires_layer1_analysis",
                "schema_change_authorized": False,
            })
        else:
            status = capability["status"]
            counts[status] += 1
            result = {
                "knowledge_id": entry["knowledge_id"],
                "topic": topic,
                "statement": entry["statement"],
                "coverage": status,
                "psr_versions": list(capability["psr_versions"]),
                "features": list(capability["features"]),
                "limitation": capability["limitation"],
                "provenance": {
                    "knowledge_type": entry["knowledge_type"],
                    "source": entry["source"],
                    "provider": entry["provider"],
                    "date_recorded": entry["date_recorded"],
                    "scope": entry["scope"],
                    "confidence": entry["confidence"],
                },
            }
            if status == "unsupported":
                proposals.append({
                    "requirement_id": f"requirement:{entry['knowledge_id']}",
                    "knowledge_ids": [entry["knowledge_id"]],
                    "topic": topic,
                    "reason": capability["limitation"],
                    "status": "candidate_requirement_notation_gap_unvalidated",
                    "schema_change_authorized": False,
                })
        results.append(result)

    return {
        "report_version": "0.1",
        "analysis": "read_only_knowledge_to_psr_capability_mapping",
        "knowledge_base_id": resource.get("knowledge_base_id"),
        "knowledge_entry_count": len(entries),
        "summary": counts,
        "empty_knowledge_base": len(entries) == 0,
        "entry_results": results,
        "candidate_requirements": proposals,
        "policy": {
            "notation_modified": False,
            "knowledge_modified": False,
            "automatic_registration": False,
            "coverage_semantics": "partial means a low-level representational proxy exists, not full semantic or artistic coverage",
            "unknown_topics": "unmapped; never assumed unsupported or covered",
            "human_approval_required_before_adopting_notation_changes": True,
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="painting-knowledge-notation",
        description="Analyze painting-knowledge coverage against declared PSR capabilities (read-only).",
    )
    parser.add_argument("knowledge", type=Path, help="knowledge-base JSON file")
    parser.add_argument("--output", "-o", type=Path, required=True, help="write analysis report JSON")
    args = parser.parse_args(argv)
    try:
        resource = json.loads(args.knowledge.read_text(encoding="utf-8"))
        report = analyze_knowledge_coverage(resource)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Analyzed {report['knowledge_entry_count']} knowledge entries.")
        print(f"Coverage: {json.dumps(report['summary'], sort_keys=True)}")
        print(f"Candidate requirements: {len(report['candidate_requirements'])}")
        print("Read-only: notation and knowledge resources were not modified.")
        return 0
    except (OSError, json.JSONDecodeError, KnowledgeNotationError) as exc:
        parser.exit(2, f"error: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
