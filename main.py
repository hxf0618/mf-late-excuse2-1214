#!/usr/bin/env python3
# Revision: kept the GPS angle but cut the setup so the shared
# calming-down beat arrives sooner and lands harder.
"""A one-line late excuse, from a different angle than the usual ones.

No traffic, no alarm, no animals: this time the culprit is the GPS and
the narrator's misplaced empathy for it. Drafts were scored on scene,
voice, and twist; the recalculating line won because everyone has
heard that disappointed tone, and pulling over to comfort a satnav is
the confession that sells it.
"""

import os
import sys

MAX_CHARS = 160

# (line, scene, voice, twist) -- hand-scored while drafting, 0-5 each.
CANDIDATES = [
    ("Sorry I'm late, I got ready in ten minutes and spent twenty-five deciding if that was suspiciously fast.", 3, 5, 4),
    ("My shower ran cold mid-shampoo, so I finished the job like a penguin being baptised.", 4, 4, 3),
    ("Sorry -- my GPS kept saying 'recalculating' in a tone like I'd disappointed it, so I pulled over to let us both calm down.", 5, 5, 5),
    ("I waved back at someone who wasn't waving at me and had to move house emotionally.", 3, 4, 4),
    ("The self-checkout accused me of stealing a banana and I stayed to clear my name.", 4, 4, 4),
    ("My shoelace snapped, then the spare snapped, and I took the hint from the universe personally.", 3, 4, 3),
]


def pick(candidates):
    """Return the highest-scoring line that fits the gate."""
    valid = [c for c in candidates if 0 < len(c[0]) <= MAX_CHARS and "\n" not in c[0]]
    if not valid:
        raise ValueError("no candidate fits the one-line limit")
    return max(valid, key=lambda c: c[1] + c[2] + c[3])[0]


def main():
    line = pick(CANDIDATES)
    out_dir = "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line)
    else:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
