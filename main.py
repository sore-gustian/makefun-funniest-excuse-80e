"""Gerald, 2 Leaves Down.

Revision: give the plant a name and a timestamp, because specifics are
what make an excuse sound like a report instead of a joke. Gerald, two
leaves down at 6:12, first-person deadpan, and "opens up" still does
double duty for a plant and a confidant in the final clause.
"""

import os

ENTRY = (
    "Can't come in: Gerald, my houseplant, is in a depressive episode "
    "— 2 leaves down at 6:12, and I'm the only one he opens up to."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "the brief caps the excuse at 160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
