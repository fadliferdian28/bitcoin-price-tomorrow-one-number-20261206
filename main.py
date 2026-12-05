"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only and deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY_TEXT = (
    "BTC $42,000 at the 00:00 UTC close on 7 December. "
    "The flush that broke $43,303 and tagged $41,334 has produced no bounce, "
    "so the close settles just above the two-day low as sellers keep pressing."
)


def resolve_output_dir():
    """Return the output directory from the environment, defaulting to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def entry_destination(out_dir):
    """Return the final landing path for the entry text."""
    return os.path.join(out_dir, "entry.txt")


def check_entry_text(text):
    """Enforce the competition gate: 1 to 280 characters, not only whitespace."""
    if not 1 <= len(text) <= 280:
        raise ValueError("entry text must be 1 to 280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")


def main():
    check_entry_text(ENTRY_TEXT)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = entry_destination(out_dir)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
