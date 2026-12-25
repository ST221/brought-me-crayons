"""Entry for "Funniest One-Line Review of Your Own Life in 2026".

The year is reviewed as a foreign film: a long build-up of lessons, one trip, one waiter.
The narrator is invented.
"""

import os
import re
import sys

LONGEST = 200  # characters, from the contest's gate

REVIEW = (
    "My 2026 was a foreign film: 300 days of Italian lessons, one trip to Rome, "
    "and a waiter who heard me order and brought me crayons."
)


def check(review):
    """Stop with a reason if the review breaks a rule of the contest."""
    if not review.strip() or len(review) > LONGEST:
        sys.exit(f"review has {len(review)} characters, the gate takes 1 to {LONGEST}")
    if "\n" in review or "\r" in review:
        sys.exit("review runs over more than one line")
    # One sentence: a full stop, question or exclamation mark only at the very end.
    if len(re.findall(r"[.!?](?=\s|$)", review)) != 1 or review[-1] not in ".!?":
        sys.exit("review is not a single sentence")
    if "2026" not in review:
        sys.exit("review does not name the year it is about")
    if not review.rstrip(".!?").endswith("crayons"):
        sys.exit("the crayons are the turn, nothing may follow them")


def main():
    check(REVIEW)
    target = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as page:
        page.write(REVIEW)
    print(f"{target}: {len(REVIEW)} characters")
    print(REVIEW)


if __name__ == "__main__":
    main()
