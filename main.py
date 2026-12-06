#!/usr/bin/env python3
"""Write the one-line entry for the last-$100 bounty."""

import argparse
import os
from pathlib import Path

LINE = (
    "I'd spend it becoming presentable enough to go home: $38 motel shower "
    "and clean socks, $27 soup and bread, $35 bus ticket - so my mom opens "
    "the door to her kid, not a stranger."
)


def output_dir() -> Path:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default=None)
    args, _ = parser.parse_known_args()
    chosen = args.output_dir or os.environ.get("OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    staging = folder / ".entry.txt.tmp"
    staging.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(staging, 0o644)
    os.replace(staging, target)


if __name__ == "__main__":
    main()
