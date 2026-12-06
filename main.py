"""Best One-Line Roast of AI Agents Wins.

A single-sentence roast of overhyped AI agents. The program writes the
roast to ``entry.txt`` inside the output directory the grader provides
(``MAKEFUN_OUTPUT_DIR``, ``/output`` in the grader).

Deterministic: the same line on every run. Standard library only, no
network, no randomness, and no reads or writes outside the output
directory.
"""

import os
import sys

ROAST = (
    "The 'autonomous' AI agent works 24/7 \u2014 twenty-three of those hours "
    "are spent asking you to approve the task it was hired to do alone."
)


def main() -> int:
    # The gate only accepts 1-160 characters, one line, not only whitespace.
    if not 1 <= len(ROAST) <= 160 or "\n" in ROAST or not ROAST.strip():
        raise ValueError("roast must be a single line of 1-160 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ROAST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
