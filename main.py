"""Teddy Only Lies About Cookies.

One toddler line, negotiated through the only authority a toddler
fully trusts: the stuffed animal who was there for every bedtime.
The appeal is plain (one more story is fair), the witness is
impeached just enough to be funny (cookies), and the whole case
fits in a single breath a small kid could actually say.
"""

import os

# The line is kept in two spoken beats: Teddy's ruling first,
# then the small confession that makes him sound real.
RULING = "Teddy says one more story is fair, Mama"
CONFESSION = "and Teddy only lies about cookies"
LINE = f"{RULING}, {CONFESSION}."


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    write_entry()
