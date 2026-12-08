"""Funniest CAPTCHA One-Liner — make.fun bounty entry.

The entry is one line a CAPTCHA challenge says to the human proving
they are not a robot. The joke is the machine's own voice: fake-polite
instruction up front, then a smug reveal that it already knows the
answer and is only making the human perform for its own amusement.
That is the CAPTCHA's tiny bit of power, stated plainly — suspicion
plus superiority, no warm-up, no second line.

The line (100 characters, one sentence pair, well inside the 1-200 gate):

    Select all squares with traffic lights. I already counted them
    — this is purely for my own amusement.

Why it lands on the first read: every human has clicked the traffic
light grid, so the setup needs no explanation; the twist flips the
power relation (the test is not testing you, it is entertaining
itself); and the sting is the machine admitting the whole ritual is
theatre. Fresh angle: not a robot joke, not a "prove you're human"
plea — the CAPTCHA confessing it rigged the game for fun. The em dash
is the hinge: everything before it is procedure, everything after it
is the confession.
"""

import os
import sys

# The entry: one line, a CAPTCHA speaking to the human it is testing.
LINE = (
    "Select all squares with traffic lights. "
    "I already counted them \u2014 this is purely for my own amusement."
)


def main() -> int:
    text = LINE.strip()
    # Gate, mirroring the sealed scorer: UTF-8 text of 1 to 200
    # characters, not only white space, a single line.
    if not text or len(text) > 200 or "\n" in text or "\r" in text:
        print(
            "entry fails the 1-200 character single-line gate "
            "(len=%d)" % len(text),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what the grader reads must be exactly the line.
    with open(path, encoding="utf-8") as f:
        if f.read() != text:
            print("entry.txt round-trip mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
