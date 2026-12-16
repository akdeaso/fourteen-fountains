#!/usr/bin/env python3
"""One-Liner Laughs: A Beginner's Joke Bounty.

Writes one short funny one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). Python standard library only.
"""

import os
import sys
import tempfile

TEXT = (
    "I packed for a three-day trip, plus 14 pairs of underwear "
    "in case I fall into 14 fountains."
)

MAX_CHARS = 200

FORBIDDEN = (
    tuple(chr(c) for c in range(0x00, 0x20))
    + ("\u007f", "\u0085", "\u2028", "\u2029")
)


def validate(text):
    if not text or text.strip() == "":
        raise ValueError("entry text is empty or only whitespace")
    # A clean one-liner should not be padded at either end; stray
    # padding would make the written line differ from what a reader
    # sees quoted elsewhere, so reject it instead of trimming quietly.
    if text != text.strip():
        raise ValueError("entry text must not start or end with whitespace")
    # Repeated inner spaces look like a typing slip in a short joke
    # and waste characters from a tight budget, so treat any run of
    # two or more spaces as invalid rather than normalising it away.
    if "  " in text:
        raise ValueError("entry text must use single spaces between words")
    for ch in text:
        if ch in FORBIDDEN:
            raise ValueError(
                "entry text contains forbidden character U+%04X" % ord(ch)
            )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # The file holds the text plus one trailing newline, so the text
    # itself must fit in MAX_CHARS - 1.
    if len(text) > MAX_CHARS - 1:
        raise ValueError(
            "entry text is %d chars, over the %d limit"
            % (len(text), MAX_CHARS - 1)
        )
    return True


def main():
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write to a sibling temporary file first, then rename it over the
    # destination. A rename within one directory is atomic, so a crash
    # or a full disk midway can never leave a half-written entry.txt
    # behind for the grader to read; it sees either the old complete
    # file or the new complete one. If anything fails before the
    # rename, clean the temporary file up and let the error surface.
    fd, tmp_path = tempfile.mkstemp(
        dir=out_dir, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(TEXT + "\n")
            f.flush()
            os.fsync(f.fileno())
        # Temporary files start out readable only by their owner; give
        # the finished entry ordinary read permissions so whichever
        # user the grader runs as can open it after the rename.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    # Self-check: re-read what was written and confirm it is exactly
    # the validated text plus one trailing newline, inside the gate.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != TEXT + "\n":
        raise ValueError("written entry does not match validated text")
    if not 1 <= len(written) <= MAX_CHARS:
        raise ValueError("written entry is outside the 1-200 char gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
