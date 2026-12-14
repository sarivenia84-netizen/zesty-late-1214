"""Print and save a one-line apology for arriving late."""
from pathlib import Path

ENTRY_LINE = "Sorry I'm late — my keys were in my hand the whole time, and I owed them an apology before I could leave."


def main() -> None:
    """Write the entry to the output file and print it."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_LINE + "\n", encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
