#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight -- make.fun entry (v1 probe).

Writes one short funny line -- the 12 a.m. text from the thing you sleep
on -- to /output/entry.txt. Deterministic, stdlib only, no network, no
randomness, no reads outside this repo.

The line, in the pillow's own voice: a loyal confidant that has kept
every secret, finally drawing the line at one very specific, counted
indignity -- a drool stain shaped like Texas.
"""

LINE = (
    "You have cried into me 11 times this week and I kept every secret, "
    "but the drool stain shaped like Texas is where I draw the line."
)


def main() -> None:
    text = LINE.strip()
    # Gate, enforced in code: UTF-8, 1-140 characters, not only
    # whitespace, and ends with a period.
    assert text, "entry must not be empty"
    assert not text.isspace(), "entry must not be only whitespace"
    assert len(text) <= 140, f"entry is {len(text)} chars, over the 140 cap"
    assert text.endswith("."), "entry must end with a period"
    text.encode("utf-8")  # raises if not valid UTF-8-encodable text

    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        # A trailing newline is kept: the file is 131 bytes in total,
        # still inside the 1-140 character gate however the scorer counts it.
        f.write(text + "\n")

    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
