# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Constrained notation-gap analysis and candidate-extension validation.

This is a transparent, bounded research baseline. It does not claim general
autonomous notation invention: one declared gap class is handled by an
explicit proposal strategy, and accepted candidates are not auto-registered.
"""
from __future__ import annotations

from copy import deepcopy
from typing import Any

from painting.layer2.psr import PSRValidationError
from painting.layer2.psr_v0_2 import validate_brush_stroke_operation as _validate_brush_stroke_operation


class NotationEngineeringError(ValueError):
    """Invalid gap report or notation-extension candidate."""


BRUSHWORK_GAP = "variable_pressure_brushwork"
BRUSHWORK_EXTENSION = {
    "proposal_version": "0.1",
    "extension_id": "psr.brush-stroke",
    "base_notation": {"name": "PSR", "version": "0.1"},
    "target_notation": {"name": "PSR", "version": "0.2"},
    "gap": {
        "id": BRUSHWORK_GAP,
        "description": (
            "PSR 0.1 has geometric primitives but cannot encode a brush path "
            "whose width varies with pressure along the stroke."
        ),
        "evidence": [
            "PSR 0.1 primitive set is polyline, polygon, ellipse, and rect.",
            "PSR 0.1 style has one constant stroke_width per operation.",
        ],
    },
    "primitive": {
        "name": "brush_stroke",
        "geometry_fields": ["points", "pressure"],
        "style_fields": ["stroke", "stroke_width", "fill", "opacity"],
        "semantics": (
            "An ordered brush path. Each normalized pressure value corresponds "
            "to the point at the same index; pressure scales the base stroke width."
        ),
    },
    "constraints": {
        "minimum_points": 2,
        "maximum_points": 4096,
        "coordinates": "finite normalized values in [0, 1]",
        "pressure": "finite normalized values in [0, 1], one per point",
        "stroke_width": "finite positive number no greater than 64",
        "fill": "must be null",
        "legacy_compatibility": "PSR 0.1 documents remain unchanged and valid",
    },
    "registration_policy": "validated_candidate_not_registered",
}


def identify_notation_gaps(requirements: list[str]) -> list[dict[str, Any]]:
    """Identify gaps in the bounded, explicitly declared feature catalogue."""
    if not isinstance(requirements, list) or not all(isinstance(x, str) for x in requirements):
        raise NotationEngineeringError("requirements must be an array of strings")
    reports = []
    for feature in requirements:
        if feature == BRUSHWORK_GAP:
            reports.append({
                "gap_id": BRUSHWORK_GAP,
                "base_notation": "PSR 0.1",
                "status": "identified",
                "evidence": deepcopy(BRUSHWORK_EXTENSION["gap"]["evidence"]),
            })
        else:
            reports.append({
                "gap_id": feature,
                "base_notation": "PSR 0.1",
                "status": "unclassified",
                "evidence": ["No validated gap detector is available for this requirement."],
            })
    return reports


def propose_extension(gap_report: dict[str, Any]) -> dict[str, Any]:
    """Synthesize a candidate from a known gap; does not register it."""
    if not isinstance(gap_report, dict) or gap_report.get("gap_id") != BRUSHWORK_GAP:
        raise NotationEngineeringError("no proposal strategy exists for this gap")
    if gap_report.get("status") != "identified":
        raise NotationEngineeringError("gap must be identified before proposing an extension")
    candidate = deepcopy(BRUSHWORK_EXTENSION)
    candidate["status"] = "proposed"
    candidate["source_gap_report"] = deepcopy(gap_report)
    return candidate



def validate_brush_stroke_operation(operation: Any, constraints: dict[str, Any] | None = None) -> dict[str, Any]:
    """Layer 1 proposal-validation adapter over the Layer 2 notation validator."""
    try:
        return _validate_brush_stroke_operation(operation, constraints)
    except PSRValidationError as exc:
        raise NotationEngineeringError(str(exc)) from exc


def validate_extension_candidate(candidate: Any) -> dict[str, Any]:
    """Validate the extension contract and its executable example instance."""
    if not isinstance(candidate, dict):
        raise NotationEngineeringError("candidate must be an object")
    required = {
        "proposal_version", "extension_id", "base_notation", "target_notation",
        "gap", "primitive", "constraints", "registration_policy", "status",
        "source_gap_report", "validation_example",
    }
    if set(candidate) != required:
        raise NotationEngineeringError("candidate fields do not match the proposal contract")
    if candidate["proposal_version"] != "0.1" or candidate["extension_id"] != "psr.brush-stroke":
        raise NotationEngineeringError("unsupported proposal identity")
    if candidate["base_notation"] != {"name": "PSR", "version": "0.1"}:
        raise NotationEngineeringError("base notation must be PSR 0.1")
    if candidate["target_notation"] != {"name": "PSR", "version": "0.2"}:
        raise NotationEngineeringError("target notation must be PSR 0.2")
    if not isinstance(candidate["gap"], dict) or candidate["gap"].get("id") != BRUSHWORK_GAP:
        raise NotationEngineeringError("candidate does not address the identified gap")
    if candidate["gap"] != BRUSHWORK_EXTENSION["gap"]:
        raise NotationEngineeringError("candidate gap definition does not match its evidence")
    if candidate["primitive"] != BRUSHWORK_EXTENSION["primitive"]:
        raise NotationEngineeringError("candidate primitive contract is incomplete or inconsistent")
    if candidate["constraints"] != BRUSHWORK_EXTENSION["constraints"]:
        raise NotationEngineeringError("candidate constraints do not match the validated profile")
    source_gap = candidate["source_gap_report"]
    if not isinstance(source_gap, dict) or source_gap.get("gap_id") != BRUSHWORK_GAP or source_gap.get("status") != "identified":
        raise NotationEngineeringError("candidate must trace to an identified source gap")
    if candidate["status"] != "proposed":
        raise NotationEngineeringError("candidate status must be proposed before validation")
    example_result = validate_brush_stroke_operation(
        candidate["validation_example"], candidate["constraints"]
    )
    if candidate["registration_policy"] != "validated_candidate_not_registered":
        raise NotationEngineeringError("candidate must remain unregistered pending further review")
    return {
        "valid": True,
        "status": "validated_candidate_not_registered",
        "extension_id": candidate["extension_id"],
        "target_version": candidate["target_notation"]["version"],
        "example": example_result,
        "checks": [
            "proposal_identity",
            "base_and_target_versions",
            "gap_traceability",
            "primitive_contract",
            "sample_operation",
            "legacy_registration_guard",
        ],
    }


class ConstrainedNotationEngineer:
    """A bounded end-to-end gap -> proposal -> validation research baseline."""

    def run(self, requirements: list[str], example_operation: dict[str, Any]) -> dict[str, Any]:
        gap_reports = identify_notation_gaps(requirements)
        results = []
        for gap in gap_reports:
            if gap["status"] != "identified":
                results.append({"gap_report": gap, "status": "unresolved"})
                continue
            candidate = propose_extension(gap)
            candidate["validation_example"] = deepcopy(example_operation)
            validation = validate_extension_candidate(candidate)
            results.append({
                "gap_report": gap,
                "candidate": candidate,
                "validation": validation,
                "status": validation["status"],
            })
        return {"engineering_cycle": "bounded-v0.1", "results": results}
