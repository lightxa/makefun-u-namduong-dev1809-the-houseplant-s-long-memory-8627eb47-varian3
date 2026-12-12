"""The Houseplant's Long Memory, variant three.

Writes one passive-aggressive line, in the plant's own voice, to
/output/entry.txt as the kit contract requires. The memory is carried
by a dated timeline: a birthday gift, a winter facing the wall, and a
replacement watered in spring while this plant's soil cracked.

Pure stdlib, deterministic, no network.
"""

from pathlib import Path

ENTRY = (
    "Please don't apologise: I remember being your birthday gift in 2021, "
    "facing the wall last winter for shedding, and watching you water my "
    "replacement this spring while my cracked soil kept every date."
)


def validate(text: str) -> str:
    """Enforce the sealed gate: one non-empty line of 1 to 200 characters."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one non-empty line")
    text.encode("utf-8")
    return text


def output_path() -> Path:
    """Prefer the harness path, falling back to a local output folder."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    text = validate(ENTRY)
    try:
        output_path().write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
