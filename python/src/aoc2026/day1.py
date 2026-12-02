import sys
from enum import Enum
from math import prod
from typing import TextIO


class Mode(Enum):
    GREATEST = 1
    LEAST = 2


def main(f: TextIO, mode: Mode = Mode.GREATEST) -> int:
    counter = {}
    for line in f:
        _id = int(line.strip())
        if _id in counter:
            counter[_id] += 1
        else:
            counter[_id] = 1
    reverse = (mode == Mode.GREATEST)  # True for greatest, False for least
    sorted_counter = sorted(counter.items(), key=lambda x: x[1], reverse=reverse)
    print(f"The first five elements: {sorted_counter[:5]}")
    # assume no ties; no tie-breaker specified in the prompt
    return prod([x[0] for x in sorted_counter[:3]])


if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(filename, "r") as f:
        print("Product of the three most common IDs:")
        print(main(f, mode=Mode.GREATEST))
        f.seek(0)  # Reset file pointer to the beginning
        print("Product of the three least common IDs:")
        print(main(f, mode=Mode.LEAST))
