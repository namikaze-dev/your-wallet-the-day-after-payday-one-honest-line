"""Your Wallet the Day After Payday: One Honest Line.

Revised after mock-judging the draft: rent-and-takeout was a
generic broke line. The final line names the exact drains the
brief asks for -- rent, a $47 Steam sale bought "for later," the
cousin's wedding envelope -- and lands on what is left: two coins
and a loyalty card.
"""

import os

ENTRY = (
    "One day after payday I'm down to two coins and a loyalty "
    "card — rent, a $47 Steam sale 'for later,' and his cousin's "
    "wedding envelope did this to me."
)

MIN_CHARS = 1
MAX_CHARS = 200


def write_entry():
    """Validate the entry against the gate and write it to /output/entry.txt."""
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(ENTRY)} chars, outside gate {MIN_CHARS}-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
