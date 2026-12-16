"""Emit the missed-call excuse line for the make.fun bounty."""

import os

EXCUSE = (
    "Sorry, the join code wanted Face ID at 8:59, "
    "and Face ID rejected my toothpaste face."
)


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1 to 120 characters")
    text.encode("utf-8")


def main():
    validate(EXCUSE)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
