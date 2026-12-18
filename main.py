"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

Writes one umbrella excuse line (at most 280 characters) to
/output/entry.txt, falling back to ./entry.txt when /output is
not writable (e.g. a local run).
"""

import os
from pathlib import Path

# Revision: gave the umbrella concrete grievances — bent ribs,
# dignity in a puddle, being folded gently elsewhere — instead
# of a plain "tired of it", so it sounds like the umbrella itself.
ENTRY = (
    "I didn't vanish; I retired to the taxi rank after one gust "
    "turned me inside out and you called it 'a look.' My ribs are "
    "bent, my dignity is in a puddle, and the taxi driver at "
    "least folds me gently."
)
MAX_CHARS = 280


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")


def main() -> None:
    validate(ENTRY)
    destination = Path(os.environ.get("OUTPUT_FILE", "/output/entry.txt"))
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY, encoding="utf-8")
    except OSError:
        destination = Path("./entry.txt")
        destination.write_text(ENTRY, encoding="utf-8")
    print(f"{ENTRY} ({len(ENTRY)} chars) -> {destination}")


if __name__ == "__main__":
    main()
