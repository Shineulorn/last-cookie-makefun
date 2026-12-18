"""Entry for make.fun bounty: Last Cookie Excuse: A One-Line Comedy Bout.

Writes the entry line to /output/entry.txt as a single UTF-8 line.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = "I was preventing a family argument over who got the last bite."

MAX_CHARS = 120


def validate(entry: str) -> str:
    """Return the entry unchanged if it fits the bounty gate."""
    if not 1 <= len(entry) <= MAX_CHARS or "\n" in entry:
        raise ValueError("entry must be one line within the character gate")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    return entry


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
