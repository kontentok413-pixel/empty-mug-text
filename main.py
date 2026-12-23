"""Entrypoint for the make.fun 'What Your Empty Mug Texts You at 3 PM' bounty."""

import os
from pathlib import Path

MAX_CHARS = 160
ENTRY_TEXT = (
    "It's 3 PM. Please refill me. "
    "You just lifted me, sipped room-temperature air, "
    "and set me down like I lied to you."
)


def validate_entry(text: str) -> str:
    """Ensure the entry is single-line, trimmed UTF-8 text within the 160-character cap."""
    if not text or not text.strip():
        raise ValueError("Entry text must not be empty or whitespace-only.")
    if text != text.strip():
        raise ValueError("Entry text must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must not contain newlines or carriage returns.")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"Entry text exceeds {MAX_CHARS} characters (got {len(text)})."
        )
    text.encode("utf-8")
    return text


def write_entry(text: str, output_dir: Path) -> Path:
    """Validate and write the entry line to entry.txt inside output_dir."""
    validated = validate_entry(text)
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(validated, encoding="utf-8")
    return target


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(ENTRY_TEXT, output_dir)


if __name__ == "__main__":
    main()
