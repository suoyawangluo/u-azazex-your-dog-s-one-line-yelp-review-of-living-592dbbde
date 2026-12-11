"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single Yelp-style review, from the dog's point of view,
to /output/entry.txt (at most 199 characters).
"""

import os

REVIEW = (
    "★★★★☆ Update: he bought me a $40 bed, now sleeps diagonally across it "
    "and calls me dramatic for sighing; menu never changes, but he checks "
    "my water bowl before his coffee. Would be adopted again."
)


def main() -> None:
    # Gate check: one line, 1-199 characters (newline included stays under).
    assert "\n" not in REVIEW
    assert 1 <= len(REVIEW) <= 198, len(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
