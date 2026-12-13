# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""CLI for the Layer 1 rule-based landscape baseline."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from painting.layer1.agent import NotationGapError, RuleBasedLandscapeAgent


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="painting-agent", description="Run the fixed-rule Layer 1 landscape baseline.")
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="author a PSR score from a high-level task")
    run.add_argument("task", type=Path)
    run.add_argument("--score-output", type=Path, required=True)
    run.add_argument("--output", "--svg-output", dest="output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        task = json.loads(args.task.read_text(encoding="utf-8"))
        result = RuleBasedLandscapeAgent().run(task)
        args.score_output.parent.mkdir(parents=True, exist_ok=True)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.score_output.write_text(json.dumps(result.score, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        args.output.write_text(result.interpretation.output, encoding="utf-8")
        print(f"Authored {len(result.score['operations'])} operations using {result.notation_system}.")
        print(f"Produced {result.interpretation.capability_id} output; trace entries: {len(result.interpretation.trace)}.")
        return 0
    except (OSError, json.JSONDecodeError, ValueError, NotationGapError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        if isinstance(exc, NotationGapError):
            print(json.dumps(exc.proposals, indent=2), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
