"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single excuse line to /output/entry.txt (UTF-8).

Joke structure
--------------
The excuse reframes staying in bed as accepting a competing job
offer.  It opens with the setup ("My bed made a counteroffer"),
escalates through a tidy three-beat list of perks that mirror real
job-offer language ("better benefits, zero commute, ..."), and
lands on an idiom twist: "lying down on the job" is normally an
insult, but at this employer it is literally the job description.
That final reversal is the punchline, and because every beat is
boss-safe and familiar, the whole line reads aloud in one breath.
"""

from pathlib import Path

# Competition gate: the entry must be a single line of 1-140 chars.
MIN_CHARS = 1
MAX_CHARS = 140

# The entry line itself: 112 characters, comfortably inside the gate.
LINE = (
    "My bed made a counteroffer this morning: better benefits, "
    "zero commute, and lying down on the job is encouraged."
)

assert MIN_CHARS <= len(LINE) <= MAX_CHARS, "line outside 1-140 char gate"


OUTPUT_PATH = Path("/output/entry.txt")
FALLBACK_PATH = Path("entry.txt")


def write_entry(path: Path) -> None:
    """Write the line plus a trailing newline to ``path`` (UTF-8)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    print(LINE)
    try:
        write_entry(OUTPUT_PATH)
    except OSError:
        # /output unavailable (e.g. local run): fall back to cwd.
        write_entry(FALLBACK_PATH)


if __name__ == "__main__":
    main()
