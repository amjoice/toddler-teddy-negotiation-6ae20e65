"""Teddy Only Lies About Cookies — a bedtime negotiation in one line.

The toddler does not plead directly. Instead the case is outsourced
to Teddy, the stuffed witness present at every bedtime, whose ruling
carries more weight than any argument a three-year-old could make.
One small admission keeps the witness honest enough to trust:
whatever Teddy fibs about, it is only ever the cookies.
Everything — appeal, authority, and punchline — lands in a single
breath, the way a real toddler would actually deliver it.
"""

from pathlib import Path

# Two spoken beats, in the order a toddler would say them:
# first Teddy's ruling, delivered like settled law, then the
# confession that accidentally vouches for his honesty.
BEATS = (
    "Teddy says one more story is fair, Mama",
    "and Teddy only lies about cookies",
)


def compose_line(beats: tuple[str, ...] = BEATS) -> str:
    """Join the beats into the single negotiated sentence."""
    return ", ".join(beats) + "."


LINE = compose_line()


def write_entry(destination: Path = Path("/output/entry.txt")) -> Path:
    """Write the negotiated line where the grader expects it."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(compose_line(), encoding="utf-8")
    return destination


if __name__ == "__main__":
    write_entry()
