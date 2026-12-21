"""Santa's Late Delivery Excuse — make.fun entry.

Writes one line (130 characters, inside the 1-140 gate) to
/output/entry.txt. Pure stdlib, no network, deterministic:
the same bytes on every run.

The line was picked from several candidates for a short setup,
a fast turn, and Santa's own warm-but-frazzled voice: he put the
present under the wrong tree, then had to wait for that family
to fall asleep so he could steal it back. The laugh lands on the
last three words — Santa, of all people, committing a tiny
Christmas burglary to fix his own mistake.
"""

import os

LINE = (
    "Sorry I'm late, dear — I left your present under the wrong tree "
    "and had to wait for that family to sleep so I could steal it back."
)


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
