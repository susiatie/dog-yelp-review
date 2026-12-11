"""One-line Yelp review of living with my owner, written by the dog."""

import os

REVIEW = (
    "★★★★☆ Would live here again: he steals the blanket, "
    "I steal his socks, and 'last bite' always ends up mine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
