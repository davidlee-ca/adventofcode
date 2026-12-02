import aoc2026.day2
import pytest


@pytest.mark.parametrize(
    "starting_color, next_color, expected_distance",
    [
        ("r", "o", 1),
        ("o", "b", 3),
        ("b", "b", 6),
        ("b", "v", 1),
        ("v", "b", 5),
    ],
)
def test_get_next_distance(starting_color, next_color, expected_distance):
    result = aoc2026.day2.get_next_distance(starting_color, next_color)
    assert result == expected_distance


@pytest.mark.parametrize(
    "program, expected_distance",
    [
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_get_distance_from_program(program, expected_distance):
    result = aoc2026.day2.get_distance_from_program(program)
    assert result == expected_distance
