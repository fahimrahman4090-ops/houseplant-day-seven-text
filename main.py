"""Houseplant complaint: day seven, custody papers, raccoon finale."""

from pathlib import Path

ENTRY = (
    "Seven days, no water. The cactus is thriving on spite, the fern "
    "has filed for custody, and I'm drinking condensation off your "
    "window like a raccoon."
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 160


def validate(entry: str) -> None:
    assert entry.strip() and 1 <= len(entry) <= MAX_CHARS
    assert "\n" not in entry


def write_entry(entry: str = ENTRY, output: Path = OUTPUT) -> Path:
    validate(entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")
    return output


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
