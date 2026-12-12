"""Write the dog's one-line Yelp review to the output entry file."""

import os
from pathlib import Path

REVIEW = (
    "★★★★☆ He murders Chopin nightly, apologizes to the piano, then plays "
    "one soft song with my chin on his foot. Mrs. Alvarez bangs the wall; "
    "I get the encore."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, "review must fit the 199-character gate"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
