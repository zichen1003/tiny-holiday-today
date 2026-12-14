"""Write one tiny invented holiday for today to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Five-Minute Museum Day: label a spoon 'circa breakfast,' shelve two "
    "treasures beside it, and tour it all for one imaginary grape."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
