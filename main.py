"""One Line to Your Younger Self — the single line you would send back in time.

The entry is one line, in English, that only this person's older self could
write: a warning that lands in a breath and stays after a single reading.
This program prints exactly that line and nothing else, so the printed output
is the entry itself.
"""

LINE = "Buy the Bitcoin, skip the haircut, and stop texting her \u2014 she screenshots everything and your future self is still paying for it."

MAX_CHARS = 200


def main() -> None:
    assert len(LINE) <= MAX_CHARS, "line exceeds the 200-character cap"
    print(LINE)


if __name__ == "__main__":
    main()
