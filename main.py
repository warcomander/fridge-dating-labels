"""A dating profile, authored by the appliance that knows him best.

He has packed for a life elsewhere — documents in the freezer,
money hidden in the vegetables, a former partner's milk still
chilling on the shelf — and then, every night, he stays. The
fridge has watched the whole escape kit sit there, frozen solid,
and has drawn the obvious conclusion about Daniel.
"""

import os
from pathlib import Path

# The single judged line: his getaway, preserved at freezer
# temperature precisely so it never has to happen.
ENTRY = (
    "Swipe right: Daniel, 34, keeps his passport in my freezer, "
    "cash in the frozen peas, and his ex's oat milk — everything "
    "he needs to leave, kept cold so he never does."
)

LIMIT = 200


def validate(candidate: str) -> str:
    """Enforce the brief before anything reaches disk.

    One line only, between 1 and 200 characters, with no padding
    at either end — so the file the judges open holds exactly
    this sentence and nothing else.
    """
    if not 1 <= len(candidate) <= LIMIT:
        raise ValueError(
            f"entry must be 1-{LIMIT} characters, got {len(candidate)}"
        )
    if candidate != candidate.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in candidate):
        raise ValueError("entry must not carry control characters")
    return candidate


def main() -> None:
    line = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
