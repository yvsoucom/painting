"""Isolated PSR 0.2 profile validation; PSR 0.1 remains unchanged."""
from __future__ import annotations

from copy import deepcopy
from typing import Any

from painting.layer2.psr import PSRValidationError, validate_score
from painting.layer1.notation_engineering import validate_brush_stroke_operation


def validate_score_v0_2(score: Any) -> dict[str, Any]:
    """Validate a PSR 0.2 score, including pressure-sampled brush_stroke operations.

    Existing PSR 0.1 operations retain their original validation rules. The
    transformed copy is only used to reuse the stable v0.1 structural checks.
    """
    if not isinstance(score, dict):
        raise PSRValidationError("score must be a JSON object")
    if score.get("psr_version") != "0.2":
        raise PSRValidationError("psr_version must be '0.2'")
    if not isinstance(score.get("operations"), list):
        raise PSRValidationError("operations must be an array")
    legacy_view = deepcopy(score)
    legacy_view["psr_version"] = "0.1"
    for index, operation in enumerate(score["operations"]):
        if isinstance(operation, dict) and operation.get("primitive") == "brush_stroke":
            try:
                validate_brush_stroke_operation(operation)
            except ValueError as exc:
                raise PSRValidationError(f"operations[{index}]: {exc}") from exc
            legacy_view["operations"][index] = {
                **operation,
                "primitive": "polyline",
                "geometry": {"points": operation["geometry"]["points"]},
            }
    try:
        validate_score(legacy_view)
    except PSRValidationError:
        raise
    return score
