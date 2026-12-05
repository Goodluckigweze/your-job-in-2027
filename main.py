"""Your Job in 2027: The Sharpest Line.

Writes one line to /output/entry.txt: a prediction about what AI does to
a pharmacist's work by 2027. Stdlib only.
"""

import os

LINE = (
    "By 2027, AI fills your prescription in 40 seconds; the "
    "pharmacist spends the other 39 minutes on hold with your insurer."
)


def main() -> None:
    # Fail loudly instead of shipping an invalid entry: the sealed
    # scorer requires 1-140 characters of non-whitespace UTF-8 text.
    if not (1 <= len(LINE) <= 140) or not LINE.strip():
        raise SystemExit("entry line outside the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
