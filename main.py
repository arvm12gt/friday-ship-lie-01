"""The Friday Ship Lie-Off entry.

Writes one line (140 characters or fewer) to /output/entry.txt:
the lie a developer tells themselves right before shipping on a Friday.
"""

import os

LINE = (
    "4:58pm Friday ship: flag defaults off, Dana tested rollback 2x, "
    "on-call's covered \u2014 I flipped the flag, Dana's on PTO, on-call is me."
)


def checked(line: str) -> str:
    """Gate self-check: one non-blank line of 1-140 characters."""
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} characters, cap is 140"
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(checked(LINE))


if __name__ == "__main__":
    main()
