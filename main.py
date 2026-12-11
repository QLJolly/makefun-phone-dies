"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single funny line about the moment a phone hits 1% battery
to /output/entry.txt.
"""

import os

LINE = (
    "My phone hit 1% and started rationing itself like a castaway \u2014 "
    "dimming the screen, killing apps, whispering, \u2018tell them I tried.\u2019"
)


def validate(line: str) -> str:
    """Gate check: entry must be UTF-8 text, 1-140 chars, not only whitespace."""
    if not line or not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} chars, must be 1-140")
    line.encode("utf-8")  # raises if not valid UTF-8 text
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(LINE))


if __name__ == "__main__":
    main()
