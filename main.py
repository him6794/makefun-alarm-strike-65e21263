#!/usr/bin/env python3
"""Write the alarm-strike one-liner to /output/entry.txt."""
import os

PARTS = ['I went on strike because you set me for 6:00, then spent forty minutes ', 'negotiating with the snooze button as if it were a union rep — and ', 'management lost me.']


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    text = "".join(PARTS)
    # Gate: one sentence, 1-200 chars, non-whitespace.
    assert 1 <= len(text) <= 200 and text.strip(), "entry out of gate"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
