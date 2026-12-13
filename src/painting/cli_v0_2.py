# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Command-line interface for validating and rendering provisional PSR 0.2 scores."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from painting.layer2.psr import PSRValidationError
from painting.layer2.psr_v0_2 import validate_score_v0_2
from painting.layer3.svg_v0_2 import BrushStrokeSvgInterpreter
from painting.layer3.score_analysis import analyze_score_v0_2


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="painting-psr-v0-2",
        description="Validate and render provisional PSR 0.2 scores.",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    validate = commands.add_parser("validate", help="validate a PSR 0.2 score")
    validate.add_argument("score", type=Path)
    render = commands.add_parser("render", help="render a PSR 0.2 score to SVG")
    render.add_argument("score", type=Path)
    render.add_argument("--output", "-o", type=Path, required=True)
    analyze = commands.add_parser("analyze", help="extract notation-derived structural features")
    analyze.add_argument("score", type=Path)
    analyze.add_argument("--output", "-o", type=Path, required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        score = json.loads(args.score.read_text(encoding="utf-8"))
        validate_score_v0_2(score)
        if args.command == "validate":
            print(f"Valid provisional PSR {score['psr_version']}: {score['title']}")
            return 0
        if args.command == "analyze":
            report = analyze_score_v0_2(score)
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            print(f"Analyzed {report['operation_count']} operations to {args.output}")
            return 0
        result = BrushStrokeSvgInterpreter().interpret(score)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(result.output, encoding="utf-8")
        print(
            f"Rendered {len(score['operations'])} operations with "
            f"{result.capability_id} to {args.output}"
        )
        return 0
    except (OSError, json.JSONDecodeError, ValueError, PSRValidationError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
