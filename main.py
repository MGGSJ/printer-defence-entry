"""The Printer's Defence entry. Writes the printer's one-line excuse to /output/entry.txt, as required by the competition harness (program/v1)."""
import os
PAGES = 300
FINALS = "three 'final' versions"
CRY = "one cry for help disguised as a PDF"
LINE = f"In my defence, you sent {PAGES} pages, {FINALS}, and {CRY}."
def main() -> None:
    assert 1 <= len(LINE) <= 200
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
if __name__ == "__main__":
    main()
