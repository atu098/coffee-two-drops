#!/usr/bin/env python3
"""Write the coffee-machine note for the make.fun one-line contest.

The joke runs on office logic rather than insult. Two drops are
"officially not empty" for whoever left them, so no refill was owed;
they are "technically coffee" for whoever finds them, so nothing is
technically wrong; and yet the next pot is somehow the finder's job.
Every surface word stays sweet -- "Lovely", "Truly", "teamwork at
its finest" -- so the sting arrives wrapped in praise, exactly the
register of a real note taped above a shared pot by a tired colleague
who is far too polite to say what they actually mean.
"""

import os
from pathlib import Path

# One line, family-friendly, inside the 1-180 character gate.
# The em dash is the sigh before the evidence; the colon then lists
# the culprit's two excuses back to back so the contradiction, not
# any rude word, does the accusing.
NOTE = (
    "Lovely — two drops left in the pot: officially not empty, technically "
    "coffee, and somehow still my job to brew the next pot. "
    "Truly, teamwork at its finest."
)


def output_path() -> Path:
    """Return where the entry text belongs.

    The grader may point MAKEFUN_OUTPUT_DIR at its own directory;
    otherwise the harness convention is /output/entry.txt.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def main() -> None:
    # Fail loudly rather than submit an entry the gate would reject:
    # UTF-8 text of 1-180 characters, not only whitespace.
    if not 1 <= len(NOTE) <= 180 or not NOTE.strip():
        raise ValueError(f"note must be 1-180 non-blank chars, got {len(NOTE)}")

    path = output_path()
    # Create the directory so a fresh sandbox run cannot fail just
    # because /output does not exist yet, then write the one line.
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
