"""Write the one-line 2030 prediction to /output/entry.txt."""

import os
import sys

ENTRY = "2030: my dentist's robot remembers all 32 teeth, my calendar remembers everything, and I still say 'you too' when the waiter says enjoy your meal."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    if not text or text != text.strip():
        raise ValueError("ENTRY must be non-empty with no surrounding whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("ENTRY must be one printable line, with no control characters")
    if len(text) > 280:
        raise ValueError(f"ENTRY is {len(text)} characters; the limit is 280")
    return text


def main():
    line = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(line)
    print(
        f"wrote {len(line)} characters / {len(line.split())} words to {OUTPUT_PATH}",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
