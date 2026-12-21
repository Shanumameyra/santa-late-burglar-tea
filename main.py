# SPDX-License-Identifier: MIT
"""Santa's Late Delivery Excuse — one line, written to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late. I rang the wrong bell, and a very polite burglar "
    "sat me down, made tea, and explained your whole street, house by house."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
