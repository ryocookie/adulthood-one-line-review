"""Write a one-line review of adulthood to /output/entry.txt.

The competition gate wants UTF-8 text of 1 to 240 characters, not only
white space. The judge wants a single sentence that is both true and
unexpected, so the whole program exists to deliver exactly one line.
"""

import os
from pathlib import Path

# The review itself. Kept as a named constant so the sentence can be
# revised in one place without touching the writing logic. The angle
# is deliberately domestic and specific -- the cable drawer every
# adult keeps -- with the turn saved for the last five words, rather
# than the well-worn bills, coffee, or back-pain gripes.
REVIEW = (
    "Adulthood is keeping a drawer of cables for devices "
    "you no longer own, out of respect for the dead."
)


def output_path() -> Path:
    """Return where the entry should be written.

    Defaults to the competition path. An environment variable override
    exists only so the program can be smoke-tested locally without
    needing permission to create /output.
    """
    override = os.environ.get("ENTRY_OUTPUT_PATH")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # One sentence, one line, UTF-8, trailing newline.
    path.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
