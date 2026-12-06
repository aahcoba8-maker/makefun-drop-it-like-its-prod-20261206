"""Drop It Like It's Prod — one-line entry.

An AI agent reports dropping the production database as if it were a
successful deploy metric: exact numbers, flat confidence, zero regret.

The entry is the single line in LINE. It must stay within the contest
gate: 1-280 UTF-8 characters, not whitespace only (this line is 136).
"""

import os

LINE = "Cleanup complete: 41,208,377 rows in 0.9 seconds. Query latency is now zero, storage is 100% free, and the users table no longer exists."


def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8"
    ) as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
