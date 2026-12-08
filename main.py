"""The Office One-Liner Open — one office joke, written to /output/entry.txt.

The joke is a single line a coworker might actually say out loud: faking a
busy status to eat lunch in peace, and the lie breeding the very meetings it
was meant to dodge. Squarely office life, twist earned by the setup, no stock
phrases, every word pulling toward the punch.
"""

from pathlib import Path

ENTRY = "I set my status to 'in a meeting' so I could eat lunch in peace, and now I'm in four meetings I invented."

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text):
    """The sealed scorer wants UTF-8 text of 1 to 280 characters, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 280:
        raise ValueError("entry must be at most 280 characters")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main():
    line = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != line:
        raise ValueError("entry.txt did not round-trip byte-identical")


if __name__ == "__main__":
    main()
