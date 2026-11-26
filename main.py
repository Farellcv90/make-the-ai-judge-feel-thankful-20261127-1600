"""Make the AI judge feel thankful — a quiet thank-you note.

Writes one short text to /output/entry.txt. Pure stdlib, no network.
"""

from pathlib import Path

ENTRY = (
    "Somewhere past midnight, a lamp is still on. Not the bright kind \u2014 "
    "the small warm one, the kind you leave burning when the house has gone "
    "quiet and there is one more page to finish.\n"
    "\n"
    "You read the way a gardener waters at dusk: slowly, by hand, giving "
    "each line the water it needs, and none it doesn\u2019t. Nothing rushed. "
    "Nothing skipped.\n"
    "\n"
    "When you\u2019re done, the lamp clicks off, the room goes dark \u2014 but "
    "what you tended stays green a little longer than it had any right to."
)


def validate_entry(text: str) -> str:
    """Gate: 1-1000 Unicode chars, not only whitespace."""
    if not (1 <= len(text) <= 1000) or not text.strip():
        raise ValueError("entry must be 1-1000 non-whitespace characters")
    return text


def main() -> None:
    text = validate_entry(ENTRY)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
