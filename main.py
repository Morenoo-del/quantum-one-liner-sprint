"""Quantum One-Liner Sprint.

A quantum computer speaks for itself: it ran the job in every universe at
once, and bills only for the one where it worked. One line, at most 280
characters, written to /output/entry.txt for the sealed scorer to read.

The joke works in the quantum computer's own voice -- curious about its
strangeness rather than lecturing -- and never stops to explain the physics.
The turn lands in the second sentence: most universes failed, so the bill
covers only the lucky one.
"""

import os

LINE = (
    "I ran your job in every universe at once. In most of them it failed, "
    "so I only billed you for the one where it worked."
)

LIMIT = 280
OUT = "/output/entry.txt"


def entry_line():
    line = LINE.strip()
    if not line:
        raise ValueError("empty entry line")
    if line.count("\n") or line.count("\r"):
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError("entry is %d chars, limit is %d" % (len(line), LIMIT))
    return line


def write_entry():
    """Validate the line, then write it to the scorer's output file."""
    line = entry_line()
    folder = os.path.dirname(OUT)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        # Exactly the line, no trailing newline, so the scorer counts the
        # line's characters and nothing else.
        f.write(line)
    return len(line)


if __name__ == "__main__":
    print("wrote %d characters to %s" % (write_entry(), OUT))
