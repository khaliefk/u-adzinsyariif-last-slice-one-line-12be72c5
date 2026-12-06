"""Last Slice, One Line: write one line in the voice of the last pizza slice.

The program holds a fixed shortlist of candidate lines, checks every one
against the gate (single line, 1 to 140 characters, not only whitespace),
and writes the chosen line to /output/entry.txt. When /output cannot be
written, it falls back to ./entry.txt. Standard library only, no network,
no randomness: every run writes the same bytes.
"""

from pathlib import Path

CANDIDATES = [
    "I'm the last slice: you saved room for cake, ate it over my box at midnight, then shut my lid like I was the room.",
    "He lifted the lid, took the napkin off my face, said 'breakfast,' then ate cereal over my box.",
    "Seven hands shut my lid by midnight; only the fridge light came back to check on me at 2 a.m.",
    "I survived the cheese pull, the tip debate, and Dad's second look, just to lose to cereal.",
    "You left me the little plastic table and a grease outline of seven brothers, then called it leftovers.",
    "The guy in socks stared, said 'nah,' and shut my box like closing a tab he swore he'd read later.",
    "I heard 'I'm stuffed' seven times through this lid, then watched you order dessert anyway.",
    "Everyone promised me breakfast, then the fridge light watched you pick toast like I was furniture.",
]

FINAL = CANDIDATES[0]


def check(text):
    """Raise ValueError unless text is one non-blank line of 1-140 chars."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if text.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    return text


def write_entry(text):
    """Write text to /output/entry.txt, falling back to ./entry.txt."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("./entry.txt")
        fallback.write_text(text, encoding="utf-8")
        return fallback


def main():
    for candidate in CANDIDATES:
        check(candidate)
    check(FINAL)
    if FINAL not in CANDIDATES:
        raise ValueError("FINAL must come from CANDIDATES")
    path = write_entry(FINAL)
    print(FINAL)
    print(f"characters: {len(FINAL)}")
    print(f"written: {path}")


if __name__ == "__main__":
    main()
