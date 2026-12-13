"""Constrained notation-gap analysis and candidate-extension validation.

This is a transparent, bounded research baseline. It does not claim general
autonomous notation invention: one declared gap class is handled by an
explicit proposal strategy, and accepted candidates are not auto-registered.
"""
from __future__ import annotations

from copy import deepcopy
from typing import Any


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
    """Validate one candidate PSR 0.2 brush_stroke operation."""
    limits = constraints or BRUSHWORK_EXTENSION["constraints"]
    if not isinstance(operation, dict):
        raise NotationEngineeringError("operation must be an object")
    if set(operation) != {"id", "role", "primitive", "geometry", "style"}:
        raise NotationEngineeringError("operation must contain id, role, primitive, geometry, style")
    if not isinstance(operation["id"], str) or not operation["id"].strip():
        raise NotationEngineeringError("operation id must be a non-empty string")
    if not isinstance(operation["role"], str) or not operation["role"].strip():
        raise NotationEngineeringError("operation role must be a non-empty string")
    if operation["primitive"] != "brush_stroke":
        raise NotationEngineeringError("primitive must be brush_stroke")
    geometry = operation["geometry"]
    if not isinstance(geometry, dict) or set(geometry) != {"points", "pressure"}:
        raise NotationEngineeringError("brush_stroke geometry requires points and pressure")
    points, pressure = geometry["points"], geometry["pressure"]
    if not isinstance(points, list) or not isinstance(pressure, list):
        raise NotationEngineeringError("points and pressure must be arrays")
    minimum, maximum = limits["minimum_points"], limits["maximum_points"]
    if not minimum <= len(points) <= maximum:
        raise NotationEngineeringError(f"points must contain {minimum} to {maximum} entries")
    if len(points) != len(pressure):
        raise NotationEngineeringError("pressure count must equal point count")
    for index, point in enumerate(points):
        if not isinstance(point, list) or len(point) != 2:
            raise NotationEngineeringError(f"points[{index}] must be [x, y]")
        for axis, value in zip(("x", "y"), point):
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 <= value <= 1:
                raise NotationEngineeringError(f"points[{index}].{axis} must be normalized to [0, 1]")
    for index, value in enumerate(pressure):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 <= value <= 1:
            raise NotationEngineeringError(f"pressure[{index}] must be normalized to [0, 1]")
    style = operation["style"]
    if not isinstance(style, dict) or set(style) != {"stroke", "stroke_width", "fill", "opacity"}:
        raise NotationEngineeringError("style must contain stroke, stroke_width, fill, opacity")
    color = style["stroke"]
    if not isinstance(color, str) or len(color) != 7 or not color.startswith("#"):
        raise NotationEngineeringError("stroke must be a six-digit hex color")
    try:
        int(color[1:], 16)
    except ValueError as exc:
        raise NotationEngineeringError("stroke must be a six-digit hex color") from exc
    width = style["stroke_width"]
    if isinstance(width, bool) or not isinstance(width, (int, float)) or not 0 < width <= 64:
        raise NotationEngineeringError("stroke_width must be greater than 0 and no greater than 64")
    if style["fill"] is not None:
        raise NotationEngineeringError("brush_stroke fill must be null")
    opacity = style["opacity"]
    if isinstance(opacity, bool) or not isinstance(opacity, (int, float)) or not 0 <= opacity <= 1:
        raise NotationEngineeringError("opacity must be normalized to [0, 1]")
    return {"valid": True, "primitive": "brush_stroke", "point_count": len(points)}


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
