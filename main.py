"""One-line joke about a phone dying at 1% battery.

Writes exactly one funny line to /output/entry.txt.
Standard library only, no network.
"""

import os

JOKE = "My phone died at 1% while I typed 'I love y\u2014' \u2014 now my crush thinks I'm in love with the letter y."

OUTPUT_PATH = "/output/entry.txt"
# The entry must be exactly one line: 1-140 UTF-8 characters, no trailing newline.


def main() -> None:
    if not 1 <= len(JOKE) <= 140:
        raise ValueError(
            "Joke must be 1-140 characters, got %d" % len(JOKE)
        )
    if not JOKE.strip():
        raise ValueError("Joke must not be only whitespace")
    if "\n" in JOKE or "\r" in JOKE:
        raise ValueError("Joke must be exactly one line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
