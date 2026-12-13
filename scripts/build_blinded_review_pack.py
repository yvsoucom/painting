# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Build a blinded, checksum-verified reviewer package from acquired Met images."""
# Reviewer-facing output is catalog-blinded; it is not guaranteed anonymous.
from __future__ import annotations
import argparse, hashlib, json, zipfile
from pathlib import Path
from typing import Any

def build_blinded_review_pack(acquired_manifest: dict[str, Any], rubric_path: Path, rubric_markdown_path: Path, repository_root: Path, output_zip: Path, identity_key_path: Path) -> dict[str, Any]:
    items = acquired_manifest.get("items")
    if not isinstance(items, list) or not items:
        raise ValueError("acquired manifest must contain a non-empty items array")
    rubric = json.loads(Path(rubric_path).read_text(encoding="utf-8"))
    if rubric.get("version") != "0.1" or not rubric.get("dimensions"):
        raise ValueError("unsupported or incomplete rubric")
    root, output_zip, identity_key_path = Path(repository_root), Path(output_zip), Path(identity_key_path)
    output_zip.parent.mkdir(parents=True, exist_ok=True)
    identity_key_path.parent.mkdir(parents=True, exist_ok=True)
    images, reviewer_rows, aliases, seen = [], [], [], set()
    for index, item in enumerate(items, start=1):
        if not isinstance(item, dict):
            raise ValueError("each manifest item must be an object")
        rid, local_path, expected = item.get("id"), item.get("local_path"), item.get("sha256")
        if not isinstance(rid, str) or not rid or rid in seen:
            raise ValueError("reference IDs must be unique non-empty strings")
        seen.add(rid)
        if not isinstance(local_path, str) or not isinstance(expected, str):
            raise ValueError(f"{rid}: missing local_path or sha256")
        path = root / local_path
        if not path.is_file():
            raise ValueError(f"{rid}: missing image file: {local_path}")
        payload = path.read_bytes()
        digest = hashlib.sha256(payload).hexdigest()
        if digest != expected:
            raise ValueError(f"{rid}: SHA-256 mismatch")
        if len(payload) != item.get("byte_size"):
            raise ValueError(f"{rid}: byte size mismatch")
        suffix = path.suffix.lower()
        if suffix not in {".jpg", ".jpeg", ".png", ".webp"}:
            raise ValueError(f"{rid}: unsupported image extension")
        alias = f"painting-{index:03d}"
        archive_path = f"images/{alias}{suffix}"
        images.append((archive_path, payload))
        reviewer_rows.append({"image_id": alias, "image_path": archive_path, "ratings": [], "overall_notes": "", "missing_dimensions": []})
        aliases.append({"image_id": alias, "reference_id": rid, "object_number": item.get("object_number"), "title": item.get("title"), "artist": item.get("artist"), "period": item.get("period"), "source_page": item.get("source_page"), "sha256": digest})
    template = {"submission_version":"0.1","reviewer_id":"","rubric_version":rubric["version"],"completed_at":"","independent_review_confirmed":False,"images":reviewer_rows}
    readme = """# Blinded Painting Review Package v0.1

This package contains anonymized image IDs and the proposed visual-review rubric. It omits artist names, object titles, dates, institutional notes, and source catalog identifiers.

1. Review each image independently; do not discuss scores with other reviewers.
2. Give each assessable dimension an integer score from 1 to 5 and an image-grounded rationale.
3. If a dimension cannot be assessed, omit its rating and list its ID in missing_dimensions; explain why in overall_notes.
4. Complete review-template.json. Use a study pseudonym, not personal contact details.
5. Set independent_review_confirmed to true only after completing the review independently.
6. Return the completed JSON to the coordinator without changing images or rubric definitions.

The rubric is a proposed pilot instrument, not expert-validated. Scores are ordinal judgments, not universal measures of artistic merit. No model scores or curatorial interpretations are included.
"""
    output_zip = output_zip.resolve()
    with zipfile.ZipFile(output_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("README.md", readme)
        archive.writestr("rubric.json", json.dumps(rubric, ensure_ascii=False, indent=2) + "\n")
        archive.write(rubric_markdown_path, "rubric-guide.md")
        archive.writestr("review-template.json", json.dumps(template, ensure_ascii=False, indent=2) + "\n")
        for name, payload in images:
            archive.writestr(name, payload)
    identity_key_path.write_text(json.dumps({"key_version":"0.1","warning":"Do not disclose before independent ratings are locked.","aliases":aliases}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"output_zip":str(output_zip),"identity_key_path":str(identity_key_path),"images":len(images),"zip_sha256":hashlib.sha256(output_zip.read_bytes()).hexdigest()}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=Path("knowledge/reference-set-v0.1.acquired.json"))
    parser.add_argument("--rubric", type=Path, default=Path("knowledge/annotation-rubric-v0.1.json"))
    parser.add_argument("--rubric-guide", type=Path, default=Path("experiments/human-annotation-rubric-v0.1.md"))
    parser.add_argument("--repository-root", type=Path, default=Path("."))
    parser.add_argument("--output-zip", type=Path, default=Path("dist/blinded-review-pack-v0.1.zip"))
    parser.add_argument("--identity-key", type=Path, default=Path("private/blinded-review-key-v0.1.json"))
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    result = build_blinded_review_pack(manifest,args.rubric,args.rubric_guide,args.repository_root,args.output_zip,args.identity_key)
    print(f"Created blinded review pack with {result['images']} images")
    print(f"ZIP SHA-256: {result['zip_sha256']}")
    print(f"Identity key kept separately at: {result['identity_key_path']}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
