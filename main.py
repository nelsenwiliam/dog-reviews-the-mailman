#!/usr/bin/env python3
"""The Dog Reviews the Mailman -- make.fun bounty entry.

Writes one funny one-line review a dog gives the mailman to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: a star-rated review in the dog's own voice. A small
grievance (he never stays for belly rubs) answered by a small
triumph (he screams like a chew toy every time the dog chases
him to the gate). Dog vocabulary throughout: belly rubs, chew
toy, chase, gate. One line, tight, punchline at the end.
"""

import os
import sys

CANDIDATES = [
    # Grievance + triumph, review stars, dog words: belly rubs,
    # chew toy, chase, gate. Punchline lands on the last clause.
    "One star: he never stays for belly rubs. "
    "Five stars: he screams like a chew toy "
    "every time I chase him to the gate.",
    # Bribe angle: takes the biscuit, then the shoe.
    "The mailman tried to bribe me with a biscuit once. "
    "I took the biscuit, then I took his shoe. "
    "Negotiations continue daily at the gate.",
    # Long grudge, warm twist at the end.
    "Day 847: the mailman still comes. I still bark. "
    "He still runs. Neither of us is quitting, "
    "and honestly, I respect that. Four stars.",
]


def _pick() -> str:
    """Pick the strongest candidate: shortest complete line with
    a star rating, a grievance, a triumph, and dog vocabulary."""
    best = None
    best_score = -1
    for text in CANDIDATES:
        score = 0
        if "star" in text:
            score += 2  # it reads as a review, which is the task
        if "gate" in text or "fence" in text:
            score += 1  # the mailman's visit, at the dog's turf
        if "belly rubs" in text or "chew toy" in text:
            score += 1  # unmistakably a dog's priorities
        if len(text) <= 140:
            score += 1  # tight, one breath
        if score > best_score:
            best, best_score = text, score
    return best


# Candidate lines, scored against the judge's brief (dog's voice,
# the mailman's visit, punchline at the end, tight and complete).
# The winner: review format, a grievance plus a small triumph,
# dog vocabulary all the way through.
LINE = _pick()


def main() -> int:
    line = LINE.strip()
    if not line or line != line.strip():
        print("entry must not be blank or padded", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(f"entry is {len(line)} chars, must be 1-200", file=sys.stderr)
        return 1
    out_dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        out_dirs.append(env_dir)
    out_dirs.append("/output")
    out_dirs.append("out")
    last_err = None
    for out_dir in out_dirs:
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(line + "\n")
        except OSError as exc:
            last_err = exc
            continue
        print(f"wrote {len(line)} chars to {path}")
        return 0
    print(f"could not write entry.txt: {last_err}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
