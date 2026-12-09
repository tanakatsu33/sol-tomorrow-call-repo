"""Write a one-sentence SOL/USD price call for Thursday, Dec 10, 2026 to entry.txt."""

import os

# Setup: the call and its trigger, a third rejection at the $62.95 lid.
REJECTION_SETUP = (
    "SOL falls to $58.56 Thursday, Dec 10, as the $62.95 lid that capped Dec 6 and Dec 7 "
    "rejects a third time"
)
# Payoff: trapped longs from $63.25 dump, erasing the rip.
LONGS_DUMP_PAYOFF = " and longs who chased $63.25 dump, erasing the rip."

ENTRY = REJECTION_SETUP + LONGS_DUMP_PAYOFF


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    if "\n" in ENTRY:
        raise ValueError("ENTRY must be a single line (no newline characters)")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
