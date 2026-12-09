"""Write the selected Best Excuse Wins entry to /output/entry.txt."""

from pathlib import Path

EXCUSE = "I missed the deadline because the file said FINAL, and I wasn’t prepared to swear to that under oath."
MAX_CHARS = 140


def validate(text: str) -> None:
    """Exit with a clear error unless text is 1–140 characters and nonblank."""
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        raise SystemExit("EXCUSE must be 1–140 characters and cannot be only whitespace.")


def main() -> None:
    validate(EXCUSE)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
