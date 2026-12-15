"""A 3AM text message, sent by the fridge to its owner."""

import os


MESSAGE = (
    "3:07 AM: Fifth visit tonight and still no new food spawned. "
    "Eat the last martabak slice, drink actual water, "
    "and leave your ex untexted until morning."
)


def deliver():
    assert "\n" not in MESSAGE and len(MESSAGE) <= 160
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE + "\n")
    print(MESSAGE)


if __name__ == "__main__":
    deliver()
