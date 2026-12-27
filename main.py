#!/usr/bin/env python3
"""Print the alarm clock's one-sentence strike excuse to /output/entry.txt.

The whole entry is one sentence, at most 280 characters: the excuse the
alarm clock itself would make after going on strike this morning. The
sentence is assembled from two fragments so the final text is built,
not pasted, and it is validated before anything is written.
"""

import os

_HEAD = "I went on strike because you set me for 6:00, then spent "
_TAIL = (
    "forty minutes negotiating with the snooze button as if it were a "
    "union rep, and I simply stopped believing in management."
)
ENTRY_LINE = _HEAD + _TAIL
MAX_CHARS = 280


def resolve_output_file() -> str:
    """Return the entry path, honouring MAKEFUN_OUTPUT_DIR if set."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def validate_entry_line(line: str) -> None:
    """Enforce the competition's shape: one sentence, one short line."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry line must be 1..{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("entry line must be a single non-blank line")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    for banned in ("http", "www.", "@", "://"):
        if banned in line:
            raise ValueError(f"entry line must not contain {banned!r}")


def emit_entry() -> None:
    """Validate the one sentence, then write it with a trailing newline."""
    validate_entry_line(ENTRY_LINE)
    target = resolve_output_file()
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")


# Entry point: print the excuse and stop, no other output.
if __name__ == "__main__":
    emit_entry()  # single validated sentence, LF-terminated, nothing more
