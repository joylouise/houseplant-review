"""Houseplant's one-line review of its caretaker.

Entry for the make.fun bounty "Your Houseplant's One-Line Review of You":
a small program that writes one line — the performance review a houseplant
would write about its human caretaker — to /output/entry.txt.

The line is fixed and deterministic. The plant has already made up its
mind, and it is not changing it for anyone.
"""

import os

LINE = (
    'You water me like an apology, sunlight me like a rumor, '
    'and call my brown leaves "character." '
    "I am still here. Mostly out of spite."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 199
    # characters, not only white space. Fail loudly here rather than
    # shipping an invalid entry.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only white space"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
