"""Houseplant long memory entry, rebuilt fresh for transcript repair."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
EXPECTED_LENGTH = 199

OPENING = "Please don't apologise: I remember being your birthday gift in 2021,"
MIDDLE = "facing the wall last winter for shedding,"
CLOSING = (
    "and watching you water my replacement this spring "
    "while my cracked soil kept every date."
)


def assemble_line() -> str:
    """Join the three named parts into the single entry line."""
    parts = [OPENING, MIDDLE, CLOSING]
    return " ".join(parts)


def validate_line(line: str) -> None:
    """Guard the contract: one line, exact length, no stray whitespace."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(line) != EXPECTED_LENGTH:
        raise ValueError(f"expected {EXPECTED_LENGTH} chars, got {len(line)}")


def write_entry() -> Path:
    """Assemble, validate, and write the entry file, creating parents."""
    line = assemble_line()
    validate_line(line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    return OUTPUT_PATH


def main() -> None:
    written = write_entry()
    print(f"wrote {written}")


if __name__ == "__main__":
    main()
