import os

ENTRY = "2030: my dentist's robot remembers all 32 teeth, my calendar remembers everything, and I still say 'you too' when the waiter says enjoy your meal."


def main():
    # Guard the one-line contract before writing: a single short line only.
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert 0 < len(ENTRY) <= 280, f"entry length {len(ENTRY)} exceeds 280 chars"
    os.makedirs("/output", exist_ok=True)
    # Write atomically via a temp file in the same directory, then rename,
    # so a reader never sees a half-written entry.txt.
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, "/output/entry.txt")
    print(ENTRY)


if __name__ == "__main__":
    main()
