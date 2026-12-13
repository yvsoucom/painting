# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Validate and preserve original reviewer submissions outside version control."""
from __future__ import annotations
import argparse, hashlib, json, re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from scripts.analyze_reviewer_submissions import analyze_submissions, validate_submission

def intake_submissions(submission_paths: list[Path], manifest_path: Path, output_dir: Path, expected_image_ids: set[str]) -> dict[str, Any]:
    if not submission_paths:
        raise ValueError("at least one submission file is required")
    parsed, raw_records = [], []
    for path in submission_paths:
        raw = Path(path).read_bytes()
        record = json.loads(raw.decode("utf-8"))
        validated = validate_submission(record, expected_image_ids)
        parsed.append(validated)
        raw_records.append((Path(path), raw, record))
    reviewer_ids = [item["reviewer_id"] for item in parsed]
    if len(set(reviewer_ids)) != len(reviewer_ids):
        raise ValueError("duplicate reviewer IDs in intake batch")
    output_dir = Path(output_dir)
    manifest_path = Path(manifest_path)
    existing = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {"intake_version":"0.1","submissions":[]}
    existing_ids = {item["reviewer_id"] for item in existing["submissions"]}
    if existing_ids.intersection(reviewer_ids):
        raise ValueError("one or more reviewer IDs have already been received")
    for reviewer_id in reviewer_ids:
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", reviewer_id):
            raise ValueError("reviewer_id must contain only letters, numbers, underscore, or hyphen")
        if (output_dir / (reviewer_id + ".json")).exists():
            raise ValueError(f"submission file already exists for {reviewer_id}")
    output_dir.mkdir(parents=True, exist_ok=True)
    accepted_at = datetime.now(timezone.utc).isoformat()
    new_items = []
    for source_path, raw, record in raw_records:
        reviewer_id = record["reviewer_id"]
        target_name = reviewer_id + ".json"
        target = output_dir / target_name
        digest = hashlib.sha256(raw).hexdigest()
        target.write_bytes(raw)
        new_items.append({
            "reviewer_id": reviewer_id,
            "stored_path": target.as_posix(),
            "original_filename": source_path.name,
            "sha256": digest,
            "byte_size": len(raw),
            "accepted_at": accepted_at,
        })
    existing["submissions"].extend(new_items)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(existing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"accepted":len(new_items),"submissions":new_items,"manifest_path":str(manifest_path)}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--submissions", type=Path, nargs="+", required=True)
    parser.add_argument("--manifest", type=Path, default=Path("private/reviewer_submissions/intake-manifest.json"))
    parser.add_argument("--output-dir", type=Path, default=Path("private/reviewer_submissions/raw"))
    parser.add_argument("--reference-manifest", type=Path, default=Path("knowledge/reference-set-v0.1.acquired.json"), help="Acquired manifest matching the exact review-pack image order and count.")
    args = parser.parse_args()
    manifest = json.loads(args.reference_manifest.read_text(encoding="utf-8"))
    image_ids = {f"painting-{index:03d}" for index, _ in enumerate(manifest["items"], start=1)}
    result = intake_submissions(args.submissions,args.manifest,args.output_dir,image_ids)
    print(f"Accepted {result['accepted']} independent reviewer submission(s)")
    for item in result["submissions"]:
        print(f"{item['reviewer_id']}: SHA-256 {item['sha256']}")
    print(f"Private intake manifest: {result['manifest_path']}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
