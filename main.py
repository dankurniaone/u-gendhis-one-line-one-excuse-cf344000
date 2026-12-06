"""One Line, One Excuse: a game studio delays its biggest game again.

The excuse: the playtesters sided with the villain, so the writers need
six more months to make him wrong. Writes the line to /output/entry.txt.
"""

import os

LINE = (
    "We delayed the game because 9 out of 10 playtesters sided with the "
    "villain, and the writers need six more months to make him wrong."
)

# The gate: entry.txt must be UTF-8 text of 1 to 200 characters.
MIN_LEN = 1
MAX_LEN = 200


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1-200")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {os.path.join(out_dir, 'entry.txt')} ({len(text)} chars)")


if __name__ == "__main__":
    main()
