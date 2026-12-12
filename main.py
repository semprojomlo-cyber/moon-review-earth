"""One Line: The Moon's Review of Earth entry for make.fun.

Running this program writes the Moon's one-line review of Earth
into /output/entry.txt.
"""

import os

TEXT = (
    "Four billion years pulling your tides, and your brightest species "
    "lit the whole planet, then complained it could no longer see me. "
    "★★★☆☆"
)


def save_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
