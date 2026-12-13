#!/usr/bin/env python3
"""Write a one-line Yelp review, as a game character rating their player.

Entry for the make.fun bounty "Your Game Character's One-Line Yelp Review
of How You Play": a single English line of at most 199 characters with
star-rating energy and one concrete player habit (respawning into the
same death, over and over).
"""
import os

ENTRY = (
    "★☆☆☆☆ Died to the same spike pit 83 times \"learning the timing.\" "
    "I live there now — it gets my mail. Would not be controlled again."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters -> {out_path})")


if __name__ == "__main__":
    main()
