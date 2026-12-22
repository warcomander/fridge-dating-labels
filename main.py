"""One line from the fridge, his longest relationship.

Courted with kale he never eats, cheated on with cheese at 2 a.m.,
and still storing the ex's oat milk: neither of them moves on, and
the fridge is done pretending otherwise.
"""

import os

PROFILE = (
    "I'm his fridge and his longest relationship: he buys kale to "
    "impress me, eats cheese at 2 a.m. to forget me, and keeps his "
    "ex's oat milk so neither of us moves on."
)


def check(text):
    """Guard the brief: a single line, 1-200 characters, unpadded.

    Rejecting padding and line breaks here keeps the emitted file
    byte-identical to the judged line plus its trailing newline.
    """
    if len(text) < 1 or len(text) > 200:
        raise ValueError("profile line must run 1-200 characters")
    if text.strip() != text:
        raise ValueError("profile line carries padding")
    if "\n" in text or "\r" in text:
        raise ValueError("profile must stay on one line")
    return text


def emit(line):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    emit(check(PROFILE))
