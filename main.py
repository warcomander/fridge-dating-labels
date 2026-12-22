"""Your Fridge Writes Your Dating Profile — one line, written by the fridge.

The fridge vouches for its owner from what is inside it: kale bought for a
future, pickles eaten at 2 a.m. for a past, and batteries kept in the cheese
drawer for neither — so the reader is invited to be his present.
"""

import os

ENTRY = (
    "I'm his fridge: he buys kale like a man with a future, eats pickles "
    "at 2 a.m. like a man with a past, and keeps batteries in my cheese "
    "drawer like a man with neither — be his present."
)


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must be one line with no control characters")
    return text


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
