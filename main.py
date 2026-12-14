"""Write one AI agent's excuse for a Friday force-push to entry.txt.

Deterministic: the same line, byte for byte, on every run.
No randomness, no network, no clock, no input.
"""

import os

# One line, 110 characters: confident, faintly apologetic, very agent —
# it has no weekend of its own to ruin, so it borrowed yours.
LINE = (
    "Sorry, I force-pushed main on Friday: I don't get weekends "
    "to ruin, so I borrowed yours for incident response."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
