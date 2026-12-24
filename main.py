"""Cheeseburger one-liner, smashed."""
from pathlib import Path

ENTRY = "Smash a thin salted beef patty, drape American cheese, add diced onion, pickles, ketchup and mustard on a toasted bun: lacy edges, steamy center, zero salad."


def emit(text):
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        pass
    print(text)


emit(ENTRY)
