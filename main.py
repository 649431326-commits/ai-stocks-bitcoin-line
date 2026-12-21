"""One-line entry: AI stocks vs Bitcoin over the next 12 months.

Writes the entry line to /output/entry.txt.
"""

import os

LINE = (
    "AI stocks win the next 12 months — cash flows compound every quarter, "
    "while Bitcoin just waits for a bigger believer to show up."
)

MAX_CHARS = 180


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, max {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
