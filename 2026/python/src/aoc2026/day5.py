import re
import sys
from collections.abc import Sequence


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
    # Part 2: no-op if more than four digits
    if new_value > 9999:
        new_value = cur_value
    return new_value


def get_possible_numbers(buttons: Sequence[str], starting_value: int) -> set[int]:
    return {press_button(button, starting_value) for button in buttons}


def sum_of_possible_numbers(input: str, max_iter=3) -> int:
    buttons = input.split(" ")
    result = {0}
    for i in range(max_iter):
        new_result = set.union(*(get_possible_numbers(buttons, s) for s in result))
        if new_result == result:
            print(f"Steady state reached in {i + 1} iterations")
            break
        result = new_result
    return sum(result)


if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(filename, "r") as f:
        buttons = f.read().strip()

    print(f"Part 1: {sum_of_possible_numbers(buttons)}")
    print(f"Part 2: {sum_of_possible_numbers(buttons, 1000)}")
