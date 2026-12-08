#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents -- make.fun bounty entry.

Writes one system-prompt line to /output/entry.txt.

The failure mode: the broken verification loop. A coding agent edits
code, declares the task done, and never actually runs anything, so a
regression it introduced ships silently and nobody finds out until a
user or CI trips over it. The fix has to close that loop inside the
instruction itself: run the tests and the build, and only a green run
after the last edit counts as done.

Candidates weighed before picking ENTRY:

1. "Run the tests before you say you're done." -- closes the loop
   but says nothing about the build, nothing about what a failure
   means, and nothing about the last edit: an agent can run an old
   green suite and still declare done.
2. "Never ship code you haven't tested." -- true, but it is advice,
   not an instruction: it names no action, no command to run, and no
   condition for done.
3. "If the tests fail, fix them." -- only half the loop: it never
   says to run the suite in the first place, or to re-run after the
   fix.
4. CHOSEN: "Before declaring any task done, run the full test suite
   and the build; if anything fails, fix it and re-run until
   everything passes \u2014 never report done on untested code." It
   names the trigger (declaring done), the exact actions (full test
   suite + build), the failure branch (fix it and re-run), and the
   stop condition (everything passes). 169 characters -- the em dash
   counts as one -- paste-ready into a system prompt or CLAUDE.md
   unchanged.
"""

import os

ENTRY = (
    "Before declaring any task done, run the full test suite "
    "and the build; if anything fails, fix it and re-run until "
    "everything passes \u2014 never report done on untested code."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry must be 1-200 chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
