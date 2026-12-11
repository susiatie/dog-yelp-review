#!/usr/bin/env python3
"""The dog reviews the household, Yelp style, in a single line."""

from pathlib import Path

RATING = "★★★★☆"
VERDICT = "Would live here again"
COMPLAINT = "he steals the blanket"
REVENGE = "I steal his socks"
REASON_TO_RETURN = "'last bite' always ends up mine"


def review() -> str:
    # Rating first, then the verdict, the grievance, and why he stays.
    clauses = ", ".join([COMPLAINT, REVENGE])
    return f"{RATING} {VERDICT}: {clauses}, and {REASON_TO_RETURN}."


if __name__ == "__main__":
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(review(), encoding="utf-8")
