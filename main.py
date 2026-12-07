"""Doomsday prediction entry: one line, one date, one reason.

The bounty asks for a single line: the day the world ends, followed by a
short funny reason. This module holds that line and publishes it to the
file the grader reads, deterministically, with no input and no randomness.
"""

from __future__ import annotations

import os
from pathlib import Path

PREDICTION = (
    "April 1, 2029: the universe admits reality was an April Fools' "
    "joke all along and deletes the punchline."
)

# The bounty gates the line at 1-200 chars; enforce it here so a future
# edit to the wording fails loudly instead of submitting an invalid line.
assert 1 <= len(PREDICTION) <= 200, "prediction must be 1-200 chars"


def line() -> str:
    """The prediction line exactly as it will be judged."""
    return PREDICTION


def entry_path() -> Path:
    """Where the prediction line is written.

    ENTRY_OUTPUT wins outright; otherwise OUTPUT_DIR/entry.txt; otherwise
    the sandbox default /output/entry.txt.
    """
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def publish(path: Path | None = None) -> Path:
    """Write the prediction line (plus trailing newline) to disk."""
    target = path if path is not None else entry_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line() + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


def main() -> int:
    target = publish()
    print(line())
    print(f"Wrote prediction to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
