"""Write one dog's Yelp review of its owner to /output/entry.txt.

The review is fixed text: the dog has lived with him long enough to
know the midnight fridge routine, the dropped bite, and the verdict.
"""

import os

LINE = (
    "4 stars. At midnight he eats cold chicken in the fridge light and "
    "drops one bite 'by accident' \u2014 he thinks I don't notice. "
    "Slow service. I'm not moving out."
)


def validate(line: str) -> str:
    """Hold the line to the gate: 1-199 characters, one line, not blank."""
    assert 1 <= len(line) <= 199, "entry must be 1-199 characters"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only white space"
    assert line == line.strip(), "entry must not pad the line with spaces"
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
