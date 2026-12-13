# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Console entry points for acquired reference image quality-control tools."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from painting.layer3.reference_images import analyze_reference_image, verify_reference_manifest


def verify_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify acquired reference image bytes and metadata.")
    parser.add_argument("--manifest", type=Path, default=Path("knowledge/reference-set-v0.1.acquired.json"))
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        report = verify_reference_manifest(manifest, args.root)
        rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered, encoding="utf-8")
        print(rendered, end="")
        return 0 if report["valid"] else 1
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


def analyze_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Extract descriptive pixel statistics from acquired reference images.")
    parser.add_argument("--manifest", type=Path, default=Path("knowledge/reference-set-v0.1.acquired.json"))
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        integrity = verify_reference_manifest(manifest, args.root)
        if not integrity["valid"]:
            raise ValueError("reference image integrity check failed: " + "; ".join(integrity["errors"]))
        reports = [analyze_reference_image(args.root / item["local_path"], item["id"]) for item in manifest["items"]]
        output = {
            "dataset_id": manifest.get("dataset_id"),
            "dataset_version": manifest.get("version"),
            "analysis_version": "0.1",
            "integrity_verified": True,
            "items": reports,
            "dataset_limitations": [
                "The current four-image starter set is not representative and has no human annotations or evaluation split.",
                "These descriptive statistics are not quality scores or semantic labels."
            ]
        }
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Analyzed {len(reports)} verified reference images to {args.output}")
        return 0
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
