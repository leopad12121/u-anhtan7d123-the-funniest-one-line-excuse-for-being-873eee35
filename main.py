"""Write one one-line excuse for being late to work.

The entry is a single spoken line: the alarm clock took PTO and
the backup alarm refused to cross the picket line. Candidates
and the pick rationale live in CANDIDATES.md.
"""

import os

EXCUSE = (
    "Sorry I'm late — my alarm clock took PTO, and the backup "
    "alarm refused to cross the picket line."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only whitespace.
    assert 1 <= len(EXCUSE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
