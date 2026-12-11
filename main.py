#!/usr/bin/env python3
"""Entry program for make.fun: writes exactly one text to /output/entry.txt.

Runs with the Python 3.13 runtime, standard library only, no network.
The output path defaults to /output/entry.txt (the harness path) and can be
overridden with the OUTPUT_PATH environment variable for local testing.
"""

import os

# The entry itself: one brutally honest "Restart Required to Install
# Updates" popup line. The humour is in the popup's own voice — it gives
# your 40 unsaved tabs ten seconds to say goodbye, and offers a snooze
# button that is honest about what it really is: a reminder every four
# minutes, forever. The setup is the dreaded restart; the punchline is
# that "Remind me later" was never a rescue, only a delay.
# The line is 137 characters, inside the 1-199 gate, and it names the
# exact pain from the brief: the popup arrives mid-work, with 40 unsaved
# tabs open, and the only honest choice it offers is when to lose them.
ENTRY_TEXT = (
    "Restart required to install updates. Your 40 unsaved tabs have "
    "10 seconds to say goodbye. [Restart now] "
    "[Remind me in 4 minutes, forever]"
)


def main():
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
