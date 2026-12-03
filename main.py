"""Planet Earth v2.0 Patch Notes.

Writes a single-line patch note for Planet Earth v2.0 to /output/entry.txt.
Standard library only; deterministic output. The gate requires the file to
hold 1 to 180 characters of UTF-8 text, so the entry line stays well short
of that limit (110 characters plus a trailing newline).
"""

import os

ENTRY = "Fixed: printers now only jam when the document is urgent; all other jams have been reclassified as user error."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
