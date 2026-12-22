"""Your Fridge Writes Your Dating Profile — one line, written by the fridge.

The fridge is his longest relationship and says so: kale bought to impress
it, cheese eaten at 2 a.m. to forget it, and his ex's oat milk kept inside
it so neither of them moves on. Earnest profile voice, specific contents,
one breath.
"""

import os

ENTRY = (
    "I'm his fridge and his longest relationship: he buys kale to impress "
    "me, eats cheese at 2 a.m. to forget me, and keeps his ex's oat milk "
    "so neither of us moves on."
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
