"""One dog, one line, one honest review of the human he lives with.

The verdict below is the whole program: a fixed review, checked
against the gate (a single UTF-8 line of 1-199 characters) and then
written to /output/entry.txt for the judge to read.
"""

import os
import sys

REVIEW = (
    "4 stars. At midnight he eats cold chicken in the fridge light and "
    "drops one bite 'by accident' \u2014 he thinks I don't notice. "
    "Slow service. I'm not moving out."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def check_gate(text):
    """Refuse anything the gate would refuse, before writing a byte."""
    problems = []
    if not text.strip():
        problems.append("review is blank")
    if "\n" in text or "\r" in text:
        problems.append("review spans more than one line")
    if len(text) > MAX_CHARS:
        problems.append(f"review is {len(text)} chars, gate allows {MAX_CHARS}")
    if text != text.strip():
        problems.append("review is padded with spaces")
    text.encode("utf-8")
    return problems


def write_review(text, path=OUTPUT_PATH):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return path


def main(argv=None):
    problems = check_gate(REVIEW)
    if problems:
        for problem in problems:
            print(f"gate: {problem}", file=sys.stderr)
        return 1
    written = write_review(REVIEW)
    stars = REVIEW.split(" ", 1)[0]
    print(f"{stars} stars, {len(REVIEW)} characters, written to {written}")
    print("the dog stands by every word of it")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
