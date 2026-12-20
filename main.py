"""It Only Opens Up to Me.

Draft thinking: the excuse should sound almost responsible. A houseplant
in crisis is absurd, but the loyalty is real, and "opens up" does double
duty for a plant and a confidant, so the line lands soft and strange.
"""

import os

ENTRY = (
    "Can't come in: my houseplant is having a depressive episode, and "
    "I'm the only one it opens up to."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "the brief caps the excuse at 160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
