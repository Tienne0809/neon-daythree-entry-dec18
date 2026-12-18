#!/usr/bin/env python3
"""Write the one-line status update entry for the make.fun bounty."""

import os
from pathlib import Path

ENTRY = (
    "Day 3 status: the five-minute task took four minutes; I have been "
    "stuck in the victory lap ever since."
)


def candidate_paths() -> list[Path]:
    paths: list[Path] = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        paths.append(Path(output_dir) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path.cwd() / "entry.txt")
    return paths


def main() -> None:
    last_error: OSError | None = None
    for path in candidate_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY + "\n", encoding="utf-8")
            return
        except OSError as exc:  # best-effort fallback to the next location
            last_error = exc
    if last_error is not None:
        raise last_error


if __name__ == "__main__":
    main()
