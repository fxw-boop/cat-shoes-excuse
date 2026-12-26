"""Cat Sat on Shoes excuse entry.

Writes one funny line excusing lateness because the cat sat on
the shoes to /output/entry.txt. The gate accepts UTF-8 text of
1 to 159 characters that is not only white space.
"""

import os

LINE = (
    "Sorry I'm late: my cat is asleep on my warm shoes, staring "
    "like a tiny landlord, and moving her would void the lease on "
    "my whole morning."
)

MAX_CHARS = 159


def check(line: str) -> None:
    assert line == line.strip(), "entry must not have surrounding white space"
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, gate is {MAX_CHARS}"
    line.encode("utf-8")  # gate requires valid UTF-8


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
