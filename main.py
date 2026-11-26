"""One-line entry for make.fun's "Funniest Lost Sock Status Update" bounty.

The line is a status update from a sock that got flung onto the ceiling
fan during laundry day and has been stuck there for four days, looking
down at the family dog, who now stares up at it in worship. The sock
has decided not to correct the misunderstanding.

Line length: 107 characters (limit 120).
"""

import os

LINE = "Status: stuck on the ceiling fan. Day 4. The dog stares up at me like I'm his god. I am not correcting him."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
