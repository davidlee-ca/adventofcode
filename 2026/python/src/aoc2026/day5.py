import re
import sys
from typing import Iterable


def press_button(button: str, cur_value: int) -> int:
    new_value = 0
    if s := re.search(r"\[(\w*)\]", button):  # catch [3], [oct], [bksp]
        match s.group(1):
            case "oct":
                new_value = int(oct(cur_value)[2:])
            case "bksp":
                new_value = cur_value // 10
            case _:
                new_value = int(str(cur_value) + s.group(1))
    elif s := re.search(r"\[(\W)(\d*)\]", button):  # catch [*3], [/2]
        match s.group(1):
            case "*":
                new_value = cur_value * int(s.group(2))
            case "/":
                new_value = cur_value // int(s.group(2))
    elif s := re.search(r"\[(\d*)->(\d*)\]", button):  # catch [1 -> 5]
        new_value = int(str(cur_value).replace(s.group(1), s.group(2)))
    else:
        raise ValueError("Invalid button", button)
    return new_value


def get_possible_numbers(buttons: Iterable[str], starting_value: int) -> set[int]:
    return {press_button(button, starting_value) for button in buttons}


if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(filename, "r") as f:
        buttons = f.read().strip().split(" ")

    result = {0}
    for _ in range(3):
        result = set.union(*(get_possible_numbers(buttons, s) for s in result))
        print(sorted(list(result)))
    print(f"Part 1: {sum(result)}")
