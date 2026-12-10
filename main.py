#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line to /output/entry.txt (1-140 chars, UTF-8): at most one
sentence of context, then the line of direct speech actually said out loud
in a room and immediately regretted. Stdlib only.

The moment: a meeting where nobody mentioned the client was listening in
on speaker. The sentence escaped before the thought finished, and the
room went quiet in exactly the way a room does when everyone heard it —
that half-second where every face turns and you already know.
"""

import os

ENTRY = (
    "Nobody told me the client was on speaker. I said, 'That's the "
    "dumbest idea I've ever heard in my life.'"
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of gate"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
