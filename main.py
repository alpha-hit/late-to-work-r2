#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work (round 2 polish).

Brief: a single funniest one-line excuse for being late to work, at most
160 characters. An AI judge compares excuses two at a time and keeps the
one that lands hardest, so the line must be instantly funny, concrete,
and built on a twist the judge has not already seen a hundred times.

Three original candidates drafted for this round:

1. "My 4-year-old hid my car keys in the freezer 'so they wouldn't
   melt,' then charged me three fruit snacks and a piggyback to
   negotiate their release."
   Rejected: warm and concrete, but the kid-hid-the-keys setup is a
   well-worn family alibi and the punchline arrives a beat late.

2. "I followed my GPS's 'faster route' into a school pickup line,
   where 40 minivans and one crossing guard named Deb held me
   hostage until 8:47."
   Rejected: the named guard is a nice detail, but traffic and GPS
   detours are the most crowded excuse territory in the field.

3. "Sorry I'm late: my smart lock updated overnight, forgot my face,
   and made me sing the 16-character Wi-Fi password to my own
   doorbell camera to leave."
   Chosen: the freshest angle of the three. A lock that forgets its
   owner, a password that must be sung, and an audience of one's own
   doorbell camera stack three specific images into one tight line,
   and the humiliation lands in the final three words.

The program prints the chosen line and writes it, alone, to entry.txt
inside MAKEFUN_OUTPUT_DIR (falling back to the current directory when
the variable is unset), so the grader reads exactly one line.
"""

import os

EXCUSE = (
    "Sorry I'm late: my smart lock updated overnight, forgot my face, "
    "and made me sing the 16-character Wi-Fi password to my own "
    "doorbell camera to leave."
)


def check(line: str) -> str:
    """Enforce the brief's hard limits: one line, at most 160 characters."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single non-empty line")
    if len(line) > 160:
        raise ValueError(f"the excuse is {len(line)} characters, over the 160 cap")
    return line


def main() -> None:
    line = check(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
