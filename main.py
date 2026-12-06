"""Write one sentence for make.fun's "One-Sentence Moon Restaurant Review".

The entry is a single sentence: a restaurant review of the Moon, written
as if the diner has just eaten there. The program writes it to
/output/entry.txt; the gate requires UTF-8 text of 1-240 characters.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 240
OUTPUT_NAME = "entry.txt"

REVIEW = (
    "Three stars: the Earthrise view is the best in the solar system, the "
    "regolith risotto tastes of car park, and the bill -- freighted 384,000 "
    "km and priced by the gram -- is the only thing here with real gravity, "
    "so book the window."
)


def validate_review(review: str) -> None:
    """The gate requires UTF-8 text of 1-240 chars, one sentence, not blank."""
    if not MIN_CHARS <= len(review) <= MAX_CHARS:
        raise ValueError(
            f"review must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(review)}"
        )
    if "\n" in review or "\r" in review:
        raise ValueError("review must be a single line")
    if not review.strip():
        raise ValueError("review must not be only white space")
    # Exactly one sentence: a single terminal period, no other sentence ends.
    if not review.endswith(".") or review.count(".") != 1:
        raise ValueError("review must be exactly one sentence")


def write_entry(review: str) -> str:
    validate_review(review)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(review)
    return path


def main() -> None:
    write_entry(REVIEW)


if __name__ == "__main__":
    main()
