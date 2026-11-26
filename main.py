"""Funniest Cat Voicemail Greeting — make.fun bounty
u-eager-stork-81-9647-funniest-cat-voicemail-greeting-8eaad443

Writes one voicemail greeting, recorded by a cat, to /output/entry.txt.
Gate: UTF-8, 1-120 characters, one line, not only whitespace.
The chosen line is 106 characters.
"""

import os

ENTRY = "You've reached Mittens. I'm busy pushing your favorite mug off the table. Leave a message after the crash."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
