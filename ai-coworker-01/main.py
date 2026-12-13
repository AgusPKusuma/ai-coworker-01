"""AI Coworker One-Liner Sprint entry.

Writes one funny line about working with an AI coworker to
/output/entry.txt, as the competition gate requires (UTF-8,
1 to 120 characters, a single line).
"""

import os

LINE = (
    "I asked my AI coworker for a second opinion; "
    "it agreed with itself in a different font."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
