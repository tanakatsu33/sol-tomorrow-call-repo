"""Write a one-sentence SOL/USD price call for Thursday, Dec 10, 2026 to entry.txt."""

import os

ENTRY = (
    "SOL falls to $58.56 Thursday, Dec 10, as the $62.95 lid that capped Dec 6 and Dec 7 "
    "rejects a third time and longs who chased $63.25 dump, erasing the rip."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
