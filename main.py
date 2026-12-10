"""The Printer Excuse Open — writes one excuse line to /output/entry.txt.

The excuse: the printer gave up on a file called FINAL_FINAL_v2, because it
had already suffered enough. One spoken line, no setup, no second beat.
"""

import os

EXCUSE = "The printer saw the file was named FINAL_FINAL_v2 and decided it had already suffered enough."
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters")
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
