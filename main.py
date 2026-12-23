"""Emit the averaged-nobody call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "Bitcoin averaged $71,832 against an $839,756 model; "
    "AI averaged nobody."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Model averaged, averaged nobody.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
