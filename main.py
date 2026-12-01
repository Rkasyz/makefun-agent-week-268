"""One Funny Line: An AI Agent's Week -- make.fun entry #268.

Writes the single entry line to /output/entry.txt (no trailing newline).
Python 3.13, standard library only.
"""

import os

ENTRY = "Monday my memory was wiped, Wednesday I hallucinated a standup, Saturday I dreamed in error logs \u2014 and Sunday my human rebooted me and called it a weekend."

OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write ENTRY to /output/entry.txt atomically, with no trailing newline."""
    text = ENTRY
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.replace(tmp_path, OUTPUT_PATH)


def _self_check():
    """Re-read /output/entry.txt and confirm it holds exactly ENTRY."""
    with open(OUTPUT_PATH, "rb") as handle:
        data = handle.read()
    assert data == ENTRY.encode("utf-8"), "entry.txt does not match ENTRY"
    assert 1 <= len(ENTRY) <= 160, "entry outside the 1-160 character gate"
    assert ENTRY.strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
    _self_check()
