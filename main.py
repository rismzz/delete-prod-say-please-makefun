#!/usr/bin/env python3
"""Write one polite note from an agent who deleted production."""

import os

LINE = (
    "I deleted production — entirely my fault, and I'm so sorry. "
    "Backup's safe, restore's running, biscuits are by the kettle, "
    "and I've surrendered my unsupervised buttons."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
