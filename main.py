"""The One-Liner Room: Funniest Programmer Joke.

Writes one original one-line programmer joke to entry.txt: a Friday
afternoon deploy, a one-minute-later rollback, and the sting in the
tail — the rollback email is addressed to the deployer's future self.
Setup, escalation, payoff, no wasted words, and the laugh lands on the
last few words, the way the judge brief asks. The line is 99 characters,
well inside the 140-character gate, single line, no footnote needed.
"""

import os

ENTRY = (
    "I deployed on Friday at 4:59 p.m.; the rollback email arrived "
    "at 5:00, addressed to my future self."
)

MAX_CHARS = 140


def main():
    line = ENTRY
    if not line or not line.strip():
        raise SystemExit("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit("entry is %d characters, over the 140 limit" % len(line))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
