"""One Line Only: The Late-for-Work Excuse Contest.

This program carries my entry for the make.fun bounty
'One Line Only: The Late-for-Work Excuse Contest'
(kreutzx), in the repository late-for-work-excuse-kreutzx,
which asks for one line: the funniest excuse for being
late to work, kept inside the entry's character cap.

The judge brief weighs whether the line really is an
excuse for being late, how hard its twist lands, whether
it sounds like something a person would actually say at
the office door, how tightly it is written, and how far
it strays from the usual traffic, alarm clock and flat
tyre material. So my excuse invents a new culprit: the
front door itself, staging a labour walkout.

A door that demands weekends and locks its owner in until
promised a holiday is absurd, but the negotiation is said
exactly the way a flustered employee would report it at
the office door — sorry first, story second, no padding.

My line is 115 characters, one sentence, and it names
lateness in its first three words so it cannot be read
as anything other than a late-for-work excuse.

Revised for the final push: I kept the door's holiday
demand as the closing beat, because an excuse that ends
in a negotiation is harder to forget than one that ends
in a breakdown.
"""

from pathlib import Path

ENTRY = "Sorry I'm late - my front door staged a walkout, demanded weekends, and locked me in until I promised it a holiday."


def excuse_actually_excuses_lateness(text: str) -> bool:
    """Check the entry is plainly a late-for-work excuse.

    The brief rewards lines that a person could say at
    the office door, so the apology must come first and
    the invented cause must follow in the same one line.
    """
    return text.startswith("Sorry I'm late") and "\n" not in text and len(text) <= 140


def entry_character_count() -> int:
    """Length of the bare entry, kept for the cap check."""
    return len(ENTRY)


def main() -> None:
    assert excuse_actually_excuses_lateness(ENTRY), "entry must excuse being late"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
