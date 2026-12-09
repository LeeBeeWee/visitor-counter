"""Count groups and visitors from one plain-text file."""

import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_file", type=Path)
    path = parser.parse_args().input_file
    if not path.is_file():
        parser.exit(1, f"Input file not found: {path}\n")

    groups = 0
    visitors = 0
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        value = line.strip()
        if not value:
            continue
        if not value.isascii() or not value.isdecimal():
            parser.exit(1, f"Line {line_number}: expected a non-negative integer\n")
        groups += 1
        visitors += int(value)
    print(f"groups={groups} visitors={visitors}")


if __name__ == "__main__":
    main()
