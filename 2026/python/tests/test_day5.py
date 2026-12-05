from aoc2026.day5 import *

# Screen initially displays the value of 0.
# Behaviour is not defined when the displayed value is negative.
# However, given the interface in Part 1, the displayed value cannot be negative.


def test_append_digit() -> None:
    # [A] appends A to the displayed value.
    result = 0
    result = press_button("[3]", result)
    assert result == 3
    result = press_button("[5]", result)
    assert result == 35
    result = press_button("[79]", result)
    assert result == 3579


def test_multiply() -> None:
    # [*A] multiples the displayed value by A.
    result = 0
    result = press_button("[*11]", result)
    assert result == 0
    result = 123
    result = press_button("[*11]", result)
    assert result == 1353


def test_divide() -> None:
    # [/A] divides the displayed value by A, rounded down.
    # Behaviour when A == 0 is not defined
    result = 118
    result = press_button("[/7]", result)
    assert result == 16
    result = press_button("[/7]", result)
    assert result == 2


def test_substitute() -> None:
    # [A->B] replaces all instances of A in the displayed value with B
    result = 101
    result = press_button("[1->8]", result)
    assert result == 808
    result = 12012
    result = press_button("[12->8]", result)
    assert result == 808


def test_octify() -> None:
    # [oct] replaces the displayed value with the digits of its octal representation
    result = 123
    result = press_button("[oct]", result)
    assert result == 173
    result = press_button("[oct]", result)
    assert result == 255


def test_bksp() -> None:
    # [bksp] removes the rightmost digit of the displayed value
    result = 26
    result = press_button("[bksp]", result)
    assert result == 2
    result = press_button("[bksp]", result)
    assert result == 0


def test_get_possible_numbers() -> None:
    buttons = [
        "[9]",
    ]
    result = get_possible_numbers(buttons, 0)
    assert result == {9}
    buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]".split(" ")
    result = get_possible_numbers(buttons, 0)
    assert result == {0, 9}


def test_part1() -> None:
    result = {0}
    buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]".split(" ")
    for i in range(3):
        result = set.union(*(get_possible_numbers(buttons, s) for s in result))
        print(sorted(list(result)))
    assert sum(result) == 4268
