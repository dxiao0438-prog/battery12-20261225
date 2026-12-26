"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes one line to /output/entry.txt (falling back to ./entry.txt
when /output is not writable, e.g. on a local machine).
Pure standard library.
"""

import os

LINE = (
    "I'm not dying at 12%; I'm saving the rest for your 7 a.m. alarm, "
    "so my final act is watching you hit snooze."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
