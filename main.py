"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Writes a single original one-liner (well under the 200-character cap),
in the alarm clock's own voice, to /output/entry.txt, which is where
the make.fun grader reads the entry text from.
"""

import os

# The entry line: the clock's excuse, one line, no trailing newline.
LINE = (
    "I rang at 7. You slapped snooze like it owed you money, nine "
    "times. At some point a clock has to respect the relationship "
    "you've chosen."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH, text=LINE):
    """Write the one-liner to the grader's output path.

    Falls back to a local entry.txt when /output is not writable,
    so the program can also be smoke-tested outside the sandbox.
    """
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)


def main():
    # Gate checks, mirrored locally: 1..200 chars, exactly one line.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE.strip() == LINE
    write_entry()


if __name__ == "__main__":
    main()
