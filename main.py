"""Grandma's Funniest One-Liner entry.

Writes one grandma text (at most 120 characters) to /output/entry.txt.

The joke: Grandma does not beg for a call back. She runs an auction.
First grandchild to phone her inherits the house, second gets the good
china, and she signs off sweetly after shouting TICK TOCK in capitals,
exactly the way a grandma texts when she means business.
"""

import os
import sys

# The line itself. Counted carefully: it must stay within the gate's
# limit of 120 characters, and it reads in a single pass.
LINE = (
    "Honeys, I updated my will: first to call me back gets the house, "
    "second gets the good china. TICK TOCK. Love, Grandma"
)

MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"
LOCAL_FALLBACK = os.path.join("output", "entry.txt")


def check_line(line):
    """Return the line if it passes the gate, else raise ValueError."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d chars, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    return line


def write_entry(line, path):
    """Write the line as UTF-8 text, creating the folder if needed."""
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")
    return path


def main():
    line = check_line(LINE)
    try:
        written = write_entry(line, OUTPUT_PATH)
    except OSError:
        # Local runs may have no writable /output; the grader does.
        # Fall back beside the working directory so the line can
        # still be inspected and counted by hand.
        written = write_entry(line, LOCAL_FALLBACK)
    print("wrote %d chars to %s" % (len(line), written))
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
