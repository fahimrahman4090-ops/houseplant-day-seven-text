"""Day Seven, No Water — Houseplant Text.

Entry for make.fun bounty u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d ($2, no entry fee).
Writes the entry exactly to /output/entry.txt (gate: 1-160 characters).
"""

from pathlib import Path

ENTRY = "Seven days, no water. The cactus is thriving on spite, the fern has filed for custody, and I'm drinking condensation off your window like a raccoon."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 160 and ENTRY.strip()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
