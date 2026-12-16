"""The Printer's Defence entry.

Writes the printer's one-line excuse to /output/entry.txt,
as required by the competition harness (program/v1).
"""
import os

PAGES = 300
FINALS = "three 'final' versions"
CRY = "one cry for help disguised as a PDF"

LINE = (
    f"In my defence, you sent {PAGES} pages, {FINALS}, "
    f"and {CRY}."
)


def write_entry(path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, not blank.
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() == LINE
    assert "http" not in LINE and "www." not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        write_entry("/output/entry.txt")
    except OSError:
        # Local fallback for self-testing outside the grader sandbox.
        os.makedirs("output", exist_ok=True)
        write_entry(os.path.join("output", "entry.txt"))


if __name__ == "__main__":
    main()
