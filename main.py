"""Write the smart fridge's group-chat line to /output/entry.txt.

One sentence, premise up front (the fridge, the family group chat, the
fourth 2 AM door-opening), and the laugh saved for the last words: the
leftover chicken has seen more of you tonight than your pillow has.
"""

import os

ENTRY = (
    "Family, this is your fridge: that was the fourth 2 AM door-opening, "
    "and the leftover chicken has now seen more of you tonight than your "
    "pillow has."
)
MAX_CHARS = 180


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert ENTRY == ENTRY.strip(), "entry must not carry padding"
    assert "\n" not in ENTRY, "one sentence, one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
