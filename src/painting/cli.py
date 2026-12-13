# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Command-line interface for the PSR 0.1 reference interpreter."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

from .psr import PSRValidationError, load_score, render_svg


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="painting-psr", description="Validate and render PSR 0.1 scores.")
    commands = parser.add_subparsers(dest="command", required=True)
    validate = commands.add_parser("validate", help="validate a PSR score")
    validate.add_argument("score", type=Path)
    render = commands.add_parser("render", help="render a PSR score to SVG")
    render.add_argument("score", type=Path)
    render.add_argument("--output", "-o", type=Path, required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        score = load_score(args.score)
        if args.command == "validate":
            print(f"Valid PSR {score['psr_version']}: {score['title']}")
            return 0
        output = render_svg(score)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output, encoding="utf-8")
        print(f"Rendered {len(score['operations'])} operations to {args.output}")
        return 0
    except (OSError, ValueError, PSRValidationError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
