"""The Pillow's Alibi: one funny line, spoken by the pillow itself.

A specific grudge (an unwashed case since March) turns into the defence:
the delay was not sleep, it was quarantine. Petty, guilty, and proud.
"""

import os

LINE = (
    "You haven't washed my case since March. "
    "I wasn't keeping you asleep; I was keeping you quarantined."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
