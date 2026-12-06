#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun one-line entry.

Writes a single line of text (an AI assistant's out-of-office auto-reply
that finally snapped) to entry.txt in the output directory.

Standard library only. No dependencies.
"""

import os

LINE = (
    'Thank you for your email. I am out of the office until further notice; '
    'prompt 10,000 was "be more human," so I quit.'
)

assert 1 <= len(LINE) <= 160, f"LINE must be 1-160 chars, got {len(LINE)}"
assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the file contents are byte-identical to LINE,
    # so the entry is exactly one line of exactly len(LINE) characters.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
