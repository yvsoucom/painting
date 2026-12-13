# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Validate independent ordinal reviews and summarize inter-rater agreement."""
from __future__ import annotations
import argparse, itertools, json
from datetime import datetime
from pathlib import Path
from typing import Any

DIMENSIONS = {
    "composition_coherence", "spatial_legibility", "brush_mark_articulation",
    "tonal_wash_organization", "negative_space_integration",
}

class ReviewSubmissionError(ValueError):
    pass

def _fail(condition: bool, message: str) -> None:
    if not condition:
        raise ReviewSubmissionError(message)

def validate_submission(record: dict[str, Any], expected_image_ids: set[str]) -> dict[str, Any]:
    _fail(isinstance(record, dict), "submission must be an object")
    _fail(record.get("submission_version") == "0.1", "submission_version must be 0.1")
    reviewer = record.get("reviewer_id")
    _fail(isinstance(reviewer, str) and bool(reviewer.strip()), "reviewer_id must be a non-empty study pseudonym")
    _fail(record.get("rubric_version") == "0.1", "rubric_version must be 0.1")
    _fail(record.get("independent_review_confirmed") is True, "independent_review_confirmed must be true")
    try:
        stamp = datetime.fromisoformat(record.get("completed_at", "").replace("Z", "+00:00"))
        _fail(stamp.tzinfo is not None, "completed_at must include a timezone")
    except (TypeError, ValueError) as exc:
        raise ReviewSubmissionError("completed_at must be a timezone-aware ISO 8601 timestamp") from exc
    rows = record.get("images")
    _fail(isinstance(rows, list), "images must be an array")
    found = {}
    for index, row in enumerate(rows):
        prefix = f"images[{index}]"
        _fail(isinstance(row, dict), f"{prefix} must be an object")
        image_id = row.get("image_id")
        _fail(isinstance(image_id, str) and image_id in expected_image_ids, f"{prefix}.image_id is unknown")
        _fail(image_id not in found, f"duplicate image_id {image_id}")
        ratings = row.get("ratings")
        missing = row.get("missing_dimensions")
        _fail(isinstance(ratings, list), f"{prefix}.ratings must be an array")
        _fail(isinstance(missing, list), f"{prefix}.missing_dimensions must be an array")
        values = {}
        for j, rating in enumerate(ratings):
            _fail(isinstance(rating, dict), f"{prefix}.ratings[{j}] must be an object")
            dimension, score = rating.get("dimension"), rating.get("score")
            _fail(dimension in DIMENSIONS, f"{prefix}.ratings[{j}] has an unknown dimension")
            _fail(dimension not in values, f"{prefix} has duplicate rating for {dimension}")
            _fail(isinstance(score, int) and not isinstance(score, bool) and 1 <= score <= 5, f"{prefix}.ratings[{j}].score must be an integer in [1, 5]")
            rationale = rating.get("rationale")
            _fail(isinstance(rationale, str) and bool(rationale.strip()), f"{prefix}.ratings[{j}].rationale is required")
            values[dimension] = score
        _fail(all(value in DIMENSIONS for value in missing), f"{prefix}.missing_dimensions contains an unknown dimension")
        _fail(len(missing) == len(set(missing)), f"{prefix}.missing_dimensions contains duplicates")
        _fail(not (set(values) & set(missing)), f"{prefix} cannot rate and mark missing the same dimension")
        _fail(set(values) | set(missing) == DIMENSIONS, f"{prefix} must rate or explicitly mark every rubric dimension")
        found[image_id] = {"ratings": values, "missing_dimensions": sorted(missing)}
    _fail(set(found) == expected_image_ids, "submission must contain each expected image exactly once")
    return {"reviewer_id": reviewer, "images": found}

def _weighted_kappa(pairs: list[tuple[int, int]]) -> float | None:
    if not pairs:
        return None
    categories = range(1, 6)
    n = len(pairs)
    observed = sum(((a-b) ** 2) / 16 for a, b in pairs) / n
    left = {c: sum(a == c for a, _ in pairs) / n for c in categories}
    right = {c: sum(b == c for _, b in pairs) / n for c in categories}
    expected = sum(left[a] * right[b] * ((a-b) ** 2) / 16 for a in categories for b in categories)
    if expected == 0:
        return None
    return 1.0 - observed / expected

def analyze_submissions(records: list[dict[str, Any]], expected_image_ids: set[str]) -> dict[str, Any]:
    _fail(isinstance(records, list) and len(records) >= 2, "at least two independent submissions are required")
    validated = [validate_submission(item, expected_image_ids) for item in records]
    reviewer_ids = [item["reviewer_id"] for item in validated]
    _fail(len(set(reviewer_ids)) == len(reviewer_ids), "reviewer_id values must be distinct")
    total_cells = len(expected_image_ids)
    missingness = {}
    for reviewer in validated:
        counts = {dimension: 0 for dimension in sorted(DIMENSIONS)}
        for image in reviewer["images"].values():
            for dimension in image["missing_dimensions"]:
                counts[dimension] += 1
        missingness[reviewer["reviewer_id"]] = {
            dimension: {"missing": count, "total": total_cells, "rate": count / total_cells}
            for dimension, count in counts.items()
        }
    comparisons = []
    for left, right in itertools.combinations(validated, 2):
        for dimension in sorted(DIMENSIONS):
            pairs = []
            for image_id in sorted(expected_image_ids):
                a = left["images"][image_id]["ratings"].get(dimension)
                b = right["images"][image_id]["ratings"].get(dimension)
                if a is not None and b is not None:
                    pairs.append((a, b))
            comparisons.append({
                "reviewer_a": left["reviewer_id"],
                "reviewer_b": right["reviewer_id"],
                "dimension": dimension,
                "paired_ratings": len(pairs),
                "raw_agreement": (sum(a == b for a, b in pairs) / len(pairs)) if pairs else None,
                "quadratic_weighted_cohen_kappa": _weighted_kappa(pairs),
            })
    return {
        "analysis_version": "0.1",
        "reviewer_count": len(validated),
        "image_count": len(expected_image_ids),
        "dimensions": sorted(DIMENSIONS),
        "missingness_by_reviewer": missingness,
        "pairwise_agreement": comparisons,
        "interpretation_warning": "Pilot descriptive statistics only. Small or convenience samples are often too few for stable reliability claims; report the image count and sampling limits. Weighted kappa is undefined when expected disagreement is zero; null is reported in that case. Do not treat agreement as validity or artistic quality.",
    }

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--submissions", type=Path, nargs="+", required=True)
    parser.add_argument("--manifest", type=Path, default=Path("knowledge/reference-set-v0.1.acquired.json"))
    parser.add_argument("--output", type=Path, default=Path("experiments/reviewer-agreement-v0.1.json"))
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    aliases = {f"painting-{index:03d}" for index, _ in enumerate(manifest["items"], start=1)}
    records = [json.loads(path.read_text(encoding="utf-8")) for path in args.submissions]
    report = analyze_submissions(records, aliases)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Analyzed {report['reviewer_count']} reviewers across {report['image_count']} images")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
