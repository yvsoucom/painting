# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Rebuild the private ten-image v0.2 coordinator review pool and identity key.

The input is the original GitHub Actions acquisition artifact ZIP. The script
checks its published SHA-256, reads the nested acquisition ZIP, verifies the
ordered manifests, and delegates per-image byte/checksum validation to the
blinded-pack builder. All generated coordinator files stay under a gitignored
private directory.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import zipfile
from pathlib import Path, PurePosixPath
from typing import Any

from scripts.build_blinded_review_pack import build_blinded_review_pack

EXPECTED_ARTIFACT_SHA256 = "7cd34c7e46ad19b11e6000a20f4ffdc3bd4e3831e8d53c1ee3403e9c0cdfc31a"
EXPECTED_BASELINE_IDS = [
    "met-1986-267-62",
    "met-26-114-2",
    "met-1986-267-24",
    "met-45-97-7",
]
EXPECTED_CANDIDATE_IDS = [
    "met-2024-549-44",
    "met-2024-549-14",
    "met-2024-549-31",
    "met-1986-267-11",
    "met-1986-267-34",
    "met-1986-267-67",
]
NESTED_ARCHIVE = "met-landscape-candidates-v0.2.zip"
CANDIDATE_MANIFEST = "knowledge/reference-candidates-met-v0.2.acquired.json"


def _read_json(data: bytes, label: str) -> dict[str, Any]:
    try:
        value = json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"{label} is not valid UTF-8 JSON") from exc
    if not isinstance(value, dict) or not isinstance(value.get("items"), list):
        raise ValueError(f"{label} must be an object containing an items array")
    return value


def _safe_archive_path(name: str) -> PurePosixPath:
    path = PurePosixPath(name)
    if path.is_absolute() or not path.parts or any(part in {"", ".", ".."} for part in path.parts):
        raise ValueError(f"unsafe path in acquisition artifact: {name}")
    return path


def load_candidate_artifact(
    artifact_path: Path,
    candidate_image_dir: Path,
    expected_sha256: str = EXPECTED_ARTIFACT_SHA256,
) -> dict[str, Any]:
    """Verify and extract only the six candidate images and acquired manifest."""
    artifact_path = Path(artifact_path)
    digest = hashlib.sha256(artifact_path.read_bytes()).hexdigest()
    if digest != expected_sha256:
        raise ValueError(
            "candidate acquisition artifact SHA-256 mismatch: "
            f"expected {expected_sha256}, received {digest}"
        )

    with zipfile.ZipFile(artifact_path) as outer:
        names = outer.namelist()
        if names != [NESTED_ARCHIVE]:
            raise ValueError(f"unexpected outer artifact contents: {names}")
        nested_bytes = outer.read(NESTED_ARCHIVE)

    candidate_image_dir = Path(candidate_image_dir)
    candidate_image_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(nested_bytes)) as inner:
        if CANDIDATE_MANIFEST not in inner.namelist():
            raise ValueError(f"nested archive is missing {CANDIDATE_MANIFEST}")
        manifest = _read_json(inner.read(CANDIDATE_MANIFEST), CANDIDATE_MANIFEST)
        ids = [item.get("id") for item in manifest["items"] if isinstance(item, dict)]
        if ids != EXPECTED_CANDIDATE_IDS:
            raise ValueError(f"candidate order/IDs differ from the approved six: {ids}")

        for item in manifest["items"]:
            relative = _safe_archive_path(item.get("local_path", ""))
            if len(relative.parts) < 3 or relative.parts[0] != "data" or relative.parts[1] != "reference_images_v0.2":
                raise ValueError(f"candidate image path is outside the expected image directory: {relative}")
            if relative.as_posix() not in inner.namelist():
                raise ValueError(f"candidate image is missing from artifact: {relative}")
            payload = inner.read(relative.as_posix())
            target = candidate_image_dir / Path(relative.name)
            target.write_bytes(payload)
            item["local_path"] = target.as_posix()
    return manifest


def combine_review_manifests(
    baseline: dict[str, Any],
    candidates: dict[str, Any],
) -> dict[str, Any]:
    """Combine baseline then candidates, preserving both source item orders."""
    baseline_items = baseline.get("items")
    candidate_items = candidates.get("items")
    if not isinstance(baseline_items, list) or not isinstance(candidate_items, list):
        raise ValueError("both manifests must contain items arrays")
    baseline_ids = [item.get("id") for item in baseline_items if isinstance(item, dict)]
    candidate_ids = [item.get("id") for item in candidate_items if isinstance(item, dict)]
    if baseline_ids != EXPECTED_BASELINE_IDS:
        raise ValueError(f"baseline order/IDs differ from v0.1 review pack: {baseline_ids}")
    if candidate_ids != EXPECTED_CANDIDATE_IDS:
        raise ValueError(f"candidate order/IDs differ from v0.2 review pack: {candidate_ids}")
    items = list(baseline_items) + list(candidate_items)
    ids = [item["id"] for item in items]
    if len(items) != 10 or len(set(ids)) != 10:
        raise ValueError("review pool must contain exactly ten unique references")
    return {
        "dataset_id": "met-chinese-landscape-review-pool",
        "version": "review-pool-0.2",
        "purpose": "Private ordered input for reproducing the catalog-blinded ten-image pilot review pack.",
        "source_manifests": [
            "knowledge/reference-set-v0.1.acquired.json",
            CANDIDATE_MANIFEST,
        ],
        "ordering_rule": "four v0.1 baseline items followed by six v0.2 candidates; source order preserved",
        "items": items,
        "research_caution": (
            "Convenience sample only. No representativeness, human annotation, "
            "or evaluation split is implied."
        ),
    }


def reconstruct(
    repository_root: Path,
    baseline_manifest_path: Path,
    artifact_path: Path,
    private_dir: Path,
    expected_artifact_sha256: str = EXPECTED_ARTIFACT_SHA256,
) -> dict[str, Any]:
    root = Path(repository_root).resolve()
    private_dir = Path(private_dir)
    if not private_dir.is_absolute():
        private_dir = root / private_dir
    private_dir.mkdir(parents=True, exist_ok=True)

    baseline_path = Path(baseline_manifest_path)
    if not baseline_path.is_absolute():
        baseline_path = root / baseline_path
    baseline = _read_json(baseline_path.read_bytes(), str(baseline_path))
    candidate_manifest = load_candidate_artifact(
        artifact_path,
        private_dir / "candidate-images",
        expected_artifact_sha256,
    )
    # Convert candidate paths to repository-relative paths so the existing
    # pack builder resolves both baseline and candidate images from one root.
    for item in candidate_manifest["items"]:
        item["local_path"] = Path(item["local_path"]).resolve().relative_to(root).as_posix()

    merged = combine_review_manifests(baseline, candidate_manifest)
    merged_path = private_dir / "review-pool-v0.2.acquired.json"
    key_path = private_dir / "blinded-review-key-v0.2.json"
    pack_path = private_dir / "blinded-painting-review-pack-v0.2.zip"
    merged_path.write_text(json.dumps(merged, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    result = build_blinded_review_pack(
        merged,
        root / "knowledge/annotation-rubric-v0.1.json",
        root / "experiments/human-annotation-rubric-v0.1.md",
        root,
        pack_path,
        key_path,
    )
    with zipfile.ZipFile(pack_path) as archive:
        image_names = [name for name in archive.namelist() if name.startswith("images/")]
        template = json.loads(archive.read("review-template.json"))
        expected_aliases = [f"painting-{index:03d}" for index in range(1, 11)]
        if len(image_names) != 10 or [row["image_id"] for row in template["images"]] != expected_aliases:
            raise ValueError("reconstructed reviewer package does not have the expected ten aliases")
        if any("identity" in name.lower() or "key" in name.lower() for name in archive.namelist()):
            raise ValueError("identity material must never be included in the reviewer package")

    key = json.loads(key_path.read_text(encoding="utf-8"))
    if [row["image_id"] for row in key["aliases"]] != expected_aliases:
        raise ValueError("identity key alias sequence is inconsistent with reviewer template")
    return {
        "image_count": len(merged["items"]),
        "manifest_path": str(merged_path),
        "identity_key_path": str(key_path),
        "reviewer_pack_path": result["output_zip"],
        "reviewer_pack_sha256": result["zip_sha256"],
        "artifact_sha256": hashlib.sha256(Path(artifact_path).read_bytes()).hexdigest(),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository-root", type=Path, default=Path("."))
    parser.add_argument(
        "--baseline-manifest",
        type=Path,
        default=Path("knowledge/reference-set-v0.1.acquired.json"),
    )
    parser.add_argument("--candidate-artifact", type=Path, required=True)
    parser.add_argument("--private-dir", type=Path, default=Path("private/coordinator-review-v0.2"))
    parser.add_argument(
        "--expected-artifact-sha256",
        default=EXPECTED_ARTIFACT_SHA256,
        help="Published acquisition-artifact digest; override only for controlled tests.",
    )
    args = parser.parse_args()
    result = reconstruct(
        args.repository_root,
        args.baseline_manifest,
        args.candidate_artifact,
        args.private_dir,
        args.expected_artifact_sha256,
    )
    print(f"Reconstructed {result['image_count']} ordered references.")
    print(f"Private merged manifest: {result['manifest_path']}")
    print(f"Private identity key: {result['identity_key_path']}")
    print(f"Private reviewer package: {result['reviewer_pack_path']}")
    print(f"Reviewer package SHA-256: {result['reviewer_pack_sha256']}")
    print("Do not share the merged manifest or identity key with reviewers.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
