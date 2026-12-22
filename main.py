"""Write the one-sentence excuse to /output/entry.txt.

Gate: UTF-8 text of 1 to 240 characters, not only white space.
The entry below is 135 characters, one sentence, no trailing newline.
"""

import os

ENTRY = (
    "Sorry, I typed 'haha exactly' to the wrong chat, my landlord "
    "thumbs-upped it, and I needed three business days to face any "
    "inbox again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
