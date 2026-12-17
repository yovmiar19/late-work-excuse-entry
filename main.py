"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single excuse line to /output/entry.txt (UTF-8).
"""

import os

LINE = (
    "My bed made a counteroffer this morning: better benefits, "
    "zero commute, and lying down on the job is encouraged."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
