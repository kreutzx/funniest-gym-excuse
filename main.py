"""Entry for The Funniest Gym Excuse.

One line: the funniest excuse for skipping the gym today,
built on a fitness watch that counted anxiety as cardio.
"""

import os

ENTRY_TEXT = "I can't train today: my watch counted last night's 3 a.m. anxiety spiral as cardio, closed all three rings, and legally that makes me an athlete in recovery."


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
