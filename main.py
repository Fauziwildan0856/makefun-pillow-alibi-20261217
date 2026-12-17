#!/usr/bin/env python3
"""Entry program for the make.fun bounty "The Pillow's Alibi: One Funny Line".

Writes the one-line entry to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output, then ./entry.txt), then reads it back and
verifies the gate: UTF-8 text, 1-160 characters, required keywords.
"""

import os
import sys

ENTRY = (
    "Crease log: 6 hours, 3 naps, 1 drool lake. "
    "I filed you as permanent furniture, and furniture doesn't get a wake-up call."
)

MAX_CHARS = 160
REQUIRED_KEYWORDS = (
    "Crease log",
    "drool lake",
    "permanent furniture",
    "wake-up call",
)


def candidate_paths():
    """Yield entry.txt locations in priority order."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        yield os.path.join(output_dir, "entry.txt")
    yield os.path.join("/output", "entry.txt")
    yield os.path.join(".", "entry.txt")


def write_entry():
    """Write ENTRY to the first writable candidate path; return that path."""
    last_error = None
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(ENTRY)
            return path
        except OSError as error:
            last_error = error
            continue
    raise OSError(f"could not write entry.txt anywhere: {last_error}")


def verify(path):
    """Read entry.txt back and assert it satisfies the gate."""
    with open(path, "r", encoding="utf-8") as handle:
        content = handle.read()
    assert content == ENTRY, "entry.txt does not match the intended entry"
    assert 1 <= len(content) <= MAX_CHARS, (
        f"entry length {len(content)} outside 1-{MAX_CHARS} characters"
    )
    # The bounty asks for exactly one line: reject embedded line breaks
    # and stray padding so the file can never drift into two lines.
    assert "\n" not in content and "\r" not in content, "entry must be one line"
    assert content == content.strip(), "entry must not have leading/trailing space"
    for keyword in REQUIRED_KEYWORDS:
        assert keyword in content, f"missing required keyword: {keyword!r}"
    return content


def main():
    path = write_entry()
    content = verify(path)
    print(f"wrote {path}")
    print(f"characters: {len(content)} (limit {MAX_CHARS})")
    print(f"entry: {content}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
