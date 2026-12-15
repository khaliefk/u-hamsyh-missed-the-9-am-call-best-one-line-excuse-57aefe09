"""Write the one-line excuse entry for the make.fun bounty."""

import os

ENTRY = (
    "Sorry, I joined last week's link at 8:59 and gave my update "
    "to an empty room while you called."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(f"{path}: {len(ENTRY)} chars")
    print(ENTRY)


if __name__ == "__main__":
    main()
