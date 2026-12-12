"""The 3 A.M. Refactor Commit Message, in One Line."""

import os

ENTRY = "Simplified the auth flow into one door; please ignore the nine new locks I installed out of love."


TARGETS = ("/output/entry.txt", os.path.join("output", "entry.txt"))


def write_to(path):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


def write_entry():
    last_error = None
    for path in TARGETS:
        try:
            write_to(path)
            return path
        except OSError as error:
            last_error = error
    raise last_error


def main():
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
