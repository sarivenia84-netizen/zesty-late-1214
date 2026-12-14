"""Save and print a one-line comedy entry about a belated apology."""

from pathlib import Path

ENTRY_LINE = "Sorry I'm late. A raccoon opened a Honda in the parking lot and I had to see how it ended."
OUTPUT_FILE = Path("/output/entry.txt")


def main() -> None:
    """Write the entry to its output file and print it."""
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(f"{ENTRY_LINE}\n", encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
