"""The worst advice I ever actually followed, in one line."""

import os

ADVICE = "'Just wing it,' my brother said before my wedding toast;"
COST = "I winged it straight into calling the bride by my ex's name, twice."

LIMIT = 140


def build_entry():
    line = f"{ADVICE} {COST}"
    assert "\n" not in line
    assert 1 <= len(line) <= LIMIT
    assert "wing" in line and "bride" in line
    return line


def write_entry(text):
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


def main():
    line = build_entry()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
