#!/usr/bin/env python3
"""
Code Documentation Generator - v2

Reads PHP source files under the given source directories, asks Claude Code
(headless `claude -p`) to summarize each one (skipping unchanged files via a
content-hash cache), and writes the results to a Markdown page in the docs/
site — see tools/doc_generator/ for the implementation.
"""

import argparse
import sys
from pathlib import Path

from doc_generator.claude_client import ClaudeCallError
from doc_generator.config import DEFAULT_OUTPUT_PATH, DEFAULT_SOURCE_DIRS
from doc_generator.generator import generate


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate PHP source reference docs.")
    parser.add_argument(
        "--source",
        action="append",
        type=Path,
        help="Directory to scan for *.php (repeatable). Default: app",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help=f"Output Markdown file. Default: {DEFAULT_OUTPUT_PATH}",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Ignore the cache and regenerate every file.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    source_dirs = args.source or DEFAULT_SOURCE_DIRS
    try:
        sys.exit(generate(source_dirs, args.output, force=args.force))
    except ClaudeCallError as exc:
        print(f"Aborting: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
