"""Write one short alibi line for a make.fun bounty entry."""

import os
import sys
from pathlib import Path

TEXT = "There's a branch called fix-this-later from March 2024. Seventeen commits. The last one reverts the first, and the message just says 'sorry.'"


def output_dir() -> str:
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, else /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen is None:
        chosen = os.environ.get("OUTPUT_DIR", "/output")
    return chosen


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    dest_dir = Path(output_dir())
    dest_dir.mkdir(parents=True, exist_ok=True)
    (dest_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
