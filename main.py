"""Last Cookie Excuse entry.

Strategy notes from brainstorming:
- The judge brief puts the excuse first, so the line opens by owning
  the act plainly: I ate the last Christmas cookie.
- The turn escalates instead of punning: the cookie was not dessert,
  it was a witness to the previous cookie disappearing.
- The final two words land the punchline and stop, keeping the line
  short, family-friendly, and easy to picture at the table.
"""

import os

# First draft kept the witness idea but explained it too much; the
# trimmed version below lets the last two words do the work.
LINE = (
    "I ate the last Christmas cookie because it saw me eat "
    "the second-to-last one. Witnesses talk."
)


def checked_line() -> str:
    """Return the excuse only if it fits the one-line gate."""
    line = LINE.strip()
    if not 1 <= len(line) <= 120:
        raise ValueError("entry must be 1 to 120 characters")
    if "\n" in line:
        raise ValueError("entry must stay on one line")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(checked_line())


if __name__ == "__main__":
    main()
