"""air-sama-beda-cv: write one original funny line to entry.txt.

The program is fully deterministic: the same fixed line is written on
every run, with no input, no network, no randomness and no clock use.
"""

import os
import sys

LINE = (
    "Tidak: air keranmu berumur 4,5 miliar tahun, "
    "air galonmu baru minggu lalu \u2014 sama-sama basah, beda CV."
)

MAX_CHARS = 140


def check_line(text):
    """Reject anything that would fail the competition gate."""
    if not text:
        raise ValueError("line is empty")
    if not text.strip():
        raise ValueError("line is only whitespace")
    if text != text.strip():
        raise ValueError("line has leading or trailing whitespace: %r" % text)
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "line is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )


def main():
    check_line(LINE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)

    # Read it back and confirm the file holds exactly the line we meant.
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise ValueError("read-back mismatch: entry.txt differs from LINE")

    print("wrote %d characters to %s" % (len(LINE), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
