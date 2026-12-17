"""Write the one-line 2030 prediction to /output/entry.txt."""

import os
import sys
import tempfile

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


def write_atomically(path, text):
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    fd, temp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp_path, path)
    except BaseException:
        try:
            os.unlink(temp_path)
        except FileNotFoundError:
            pass
        raise


def main():
    line = validate(ENTRY)
    write_atomically(OUTPUT_PATH, line)
    print(line)
    print(
        f"wrote {len(line)} characters / {len(line.split())} words to {OUTPUT_PATH}",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
