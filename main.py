#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt.

The entry is a single line of 1-120 characters. It is written exactly,
followed by one trailing newline, so the output file holds one complete
text line.
"""

from pathlib import Path

ENTRY = (
    "I joined at 9 sharp, to the meeting that ended in March; "
    "your name was still on the list, so I stayed a minute."
)
OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 120


def validate(line: str) -> None:
    """Raise ValueError unless line is a single line of 1-120 characters.

    Leading or trailing whitespace is also rejected: it would be invisible
    in the output yet still count against the character limit, and a
    padded line is almost certainly an editing accident.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
        )


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    # Read the file back so a silent short write cannot pass unnoticed.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise RuntimeError(f"output mismatch: {written!r}")
    print(f"Wrote {len(ENTRY)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
