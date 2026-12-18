#!/usr/bin/env python3
"""Write the one-line status update entry for the make.fun bounty.

The gate contract is narrow on purpose: emit exactly one sentence of at
most 160 characters into ``entry.txt``. The preferred home for that file
is the directory named by ``MAKEFUN_OUTPUT_DIR``; ``/output`` is the
documented default, and the current working directory is only a last
resort so a local run still produces something inspectable.
"""

import os
from pathlib import Path

ENTRY = (
    "Day 3 status: the five-minute task took four minutes; I have been "
    "stuck in the victory lap ever since."
)


def candidate_paths() -> list[Path]:
    """Return output locations in priority order, most specific first."""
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
