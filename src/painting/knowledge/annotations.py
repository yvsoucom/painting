# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Validation helpers for provenance-separated painting annotations."""
from __future__ import annotations

from datetime import datetime
from typing import Any


class AnnotationValidationError(ValueError):
    """Raised when an annotation record violates the 0.1 contract."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise AnnotationValidationError(message)


def _nonempty(value: Any, field: str) -> None:
    _require(isinstance(value, str) and bool(value.strip()), f"{field} must be a non-empty string")


def _confidence(value: Any, field: str) -> None:
    _require(isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value <= 1,
             f"{field} must be a number in [0, 1]")


def _date_time(value: Any, field: str) -> None:
    _nonempty(value, field)
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise AnnotationValidationError(f"{field} must be an ISO 8601 date-time") from exc


def validate_annotation_record(record: dict[str, Any]) -> dict[str, Any]:
    """Validate a single annotation record without conflating source, human, or model claims."""
    _require(isinstance(record, dict), "annotation record must be an object")
    required = {
        "annotation_version", "reference_id", "source", "review_status",
        "evaluation_split", "curatorial_interpretations", "human_annotations", "model_inferences",
    }
    _require(required.issubset(record), f"missing required fields: {sorted(required - set(record))}")
    _require(record["annotation_version"] == "0.1", "annotation_version must be '0.1'")
    _nonempty(record["reference_id"], "reference_id")
    _require(record["review_status"] in {"metadata_only", "annotation_in_progress", "annotated", "reviewed"},
             "invalid review_status")
    _require(record["evaluation_split"] in {"unassigned", "development", "validation", "test"},
             "invalid evaluation_split")

    source = record["source"]
    _require(isinstance(source, dict), "source must be an object")
    for field in ("institution", "object_page", "image_uri", "rights"):
        _nonempty(source.get(field), f"source.{field}")

    curatorial = record["curatorial_interpretations"]
    humans = record["human_annotations"]
    models = record["model_inferences"]
    _require(isinstance(curatorial, list), "curatorial_interpretations must be an array")
    _require(isinstance(humans, list), "human_annotations must be an array")
    _require(isinstance(models, list), "model_inferences must be an array")

    for index, item in enumerate(curatorial):
        _require(isinstance(item, dict), f"curatorial_interpretations[{index}] must be an object")
        _nonempty(item.get("source"), f"curatorial_interpretations[{index}].source")
        _nonempty(item.get("text"), f"curatorial_interpretations[{index}].text")

    for index, item in enumerate(humans):
        prefix = f"human_annotations[{index}]"
        _require(isinstance(item, dict), f"{prefix} must be an object")
        for field in ("annotation_id", "annotator_id", "rubric_version", "rationale"):
            _nonempty(item.get(field), f"{prefix}.{field}")
        _date_time(item.get("created_at"), f"{prefix}.created_at")
        _confidence(item.get("confidence"), f"{prefix}.confidence")
        _require(isinstance(item.get("observations"), list), f"{prefix}.observations must be an array")
        _require(isinstance(item.get("regions"), list), f"{prefix}.regions must be an array")
        ratings = item.get("ratings", [])
        _require(isinstance(ratings, list), f"{prefix}.ratings must be an array")
        allowed_dimensions = {
            "composition_coherence", "spatial_legibility", "brush_mark_articulation",
            "tonal_wash_organization", "negative_space_integration",
        }
        seen_dimensions = set()
        for j, rating in enumerate(ratings):
            _require(isinstance(rating, dict), f"{prefix}.ratings[{j}] must be an object")
            dimension = rating.get("dimension")
            _require(dimension in allowed_dimensions, f"{prefix}.ratings[{j}].dimension is not in rubric v0.1")
            _require(dimension not in seen_dimensions, f"{prefix}.ratings contains duplicate dimension {dimension}")
            seen_dimensions.add(dimension)
            score = rating.get("score")
            _require(isinstance(score, int) and not isinstance(score, bool) and 1 <= score <= 5,
                     f"{prefix}.ratings[{j}].score must be an integer in [1, 5]")
            _nonempty(rating.get("rationale"), f"{prefix}.ratings[{j}].rationale")
        for j, observation in enumerate(item["observations"]):
            _require(isinstance(observation, dict), f"{prefix}.observations[{j}] must be an object")
            _nonempty(observation.get("dimension"), f"{prefix}.observations[{j}].dimension")
            _nonempty(observation.get("description"), f"{prefix}.observations[{j}].description")
        for j, region in enumerate(item["regions"]):
            _require(isinstance(region, dict), f"{prefix}.regions[{j}] must be an object")
            _nonempty(region.get("region_id"), f"{prefix}.regions[{j}].region_id")
            _nonempty(region.get("description"), f"{prefix}.regions[{j}].description")
            bbox = region.get("bbox_normalized")
            _require(isinstance(bbox, list) and len(bbox) == 4, f"{prefix}.regions[{j}].bbox_normalized must have four values")
            _require(all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in bbox),
                     f"{prefix}.regions[{j}].bbox_normalized values must be numeric")
            x, y, width, height = bbox
            _require(0 <= x <= 1 and 0 <= y <= 1 and 0 < width <= 1 and 0 < height <= 1
                     and x + width <= 1 and y + height <= 1,
                     f"{prefix}.regions[{j}].bbox_normalized must fit within [0, 1]")

    for index, item in enumerate(models):
        prefix = f"model_inferences[{index}]"
        _require(isinstance(item, dict), f"{prefix} must be an object")
        for field in ("inference_id", "model_name", "model_version", "method"):
            _nonempty(item.get(field), f"{prefix}.{field}")
        _date_time(item.get("created_at"), f"{prefix}.created_at")
        _confidence(item.get("confidence"), f"{prefix}.confidence")
        _require(isinstance(item.get("observations"), list), f"{prefix}.observations must be an array")
        _require(all(isinstance(value, str) for value in item["observations"]),
                 f"{prefix}.observations must contain strings")

    if record["review_status"] == "metadata_only":
        _require(not humans and not models, "metadata_only records cannot contain human or model annotations")
    if record["review_status"] in {"annotated", "reviewed"}:
        _require(bool(humans), "annotated/reviewed records require at least one human annotation")
    return record
