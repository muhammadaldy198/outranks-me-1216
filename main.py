import os

LINE = ("I have opened my 2024 TODO in 1,204 sessions and promoted it "
        "to 'next session' every time, so now it outranks me.")


def write_entry():
    """Write the one-line entry where the grader reads it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    write_entry()
