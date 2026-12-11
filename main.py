"""The Moon's review of Earth, in one line."""

import os

REVIEW = (
    "Four billion years of tides, and your finest trick is still "
    "leaving every light on and calling the dark empty."
)


def main() -> None:
    # Single line, at most 140 characters.
    assert 1 <= len(REVIEW) <= 140, len(REVIEW)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
