"""Last Cookie Excuse: A One-Line Comedy Bout - entry program."""

import os

# A peacekeeping excuse for the final cookie, kept under 120 chars.

ENTRY = "I was preventing a family argument over who got the last bite."
MAX_CHARS = 120


def main() -> None:
    assert 0 < len(ENTRY) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
