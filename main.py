"""Your Fridge Writes Your Dating Profile.

Writes the fridge's one-line dating profile to /output/entry.txt.

The joke is a green flag that indicts itself. Labelling leftovers is
the behaviour of a functioning adult, and the fridge — earnest,
helpful, writing the profile in good faith — reports it as one.
Then the labels testify: "probably soup" is a guess, "maybe chicken"
is a worse guess, and "do not ask" is a man who has looked at his
own cooking and chosen silence. The escalation is the character arc,
and "all from March" is the fridge quietly dating the evidence,
because a fridge always knows how long things have really been in
there. One sentence, 113 characters, deterministic, and the fridge
signs it without a flicker of doubt.
"""

import os

ENTRY = (
    "Green flag: he labels leftovers; red flag: 'probably soup,' "
    "'maybe chicken,' and 'do not ask' are all from March."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
