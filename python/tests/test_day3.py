import pytest

import aoc2026.day3

STRAIGHT_SQUARE_TEST_SETS = [
    ("#...#\n.....\n.....\n.....\n#...#", {(0, 0), (0, 4), (4, 0), (4, 4)}, 1),
    (".#..#\n.....\n.....\n.#..#\n.....", {(0, 1), (0, 4), (3, 1), (3, 4)}, 1),
    (
        "#.###\n.##.#\n##.##\n.#.#.\n.##.#",
        {
            (0, 0),
            (0, 2),
            (0, 3),
            (0, 4),
            (1, 1),
            (1, 2),
            (1, 4),
            (2, 0),
            (2, 1),
            (2, 3),
            (2, 4),
            (3, 1),
            (3, 3),
            (4, 1),
            (4, 2),
            (4, 4),
        },
        1,
    ),
    (
        "#..#\n.##.\n.##.\n#..#",
        {(0, 0), (0, 3), (1, 1), (1, 2), (2, 1), (2, 2), (3, 0), (3, 3)},
        2,
    ),
    (
        "#.#.#\n.....\n#.#.#\n.....\n#.#.#",
        {(0, 0), (0, 2), (0, 4), (2, 0), (2, 2), (2, 4), (4, 0), (4, 2), (4, 4)},
        5,
    ),
    (
        "#####\n#####\n#####\n#####\n#####",
        {
            (0, 0),
            (0, 1),
            (0, 2),
            (0, 3),
            (0, 4),
            (1, 0),
            (1, 1),
            (1, 2),
            (1, 3),
            (1, 4),
            (2, 0),
            (2, 1),
            (2, 2),
            (2, 3),
            (2, 4),
            (3, 0),
            (3, 1),
            (3, 2),
            (3, 3),
            (3, 4),
            (4, 0),
            (4, 1),
            (4, 2),
            (4, 3),
            (4, 4),
        },
        30,
    ),
    (".....\n.....\n.....\n.....\n.....", set(), 0),
    ("", set(), 0),
]

ROTATED_SQUARE_TEST_SETS = [
    ("#...#\n.....\n.....\n.....\n#...#", {(0, 0), (0, 4), (4, 0), (4, 4)}, 1),
    (".#...\n....#\n.....\n#....\n...#.", {(0, 1), (1, 4), (3, 0), (4, 3)}, 1),
    ("..#..\n.....\n#...#\n.....\n..#..", {(0, 2), (2, 0), (2, 4), (4, 2)}, 1),
    (
        "..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..",
        {(0, 2), (1, 4), (2, 1), (2, 6), (3, 3), (4, 0), (4, 5), (5, 2), (6, 4)},
        6,
    ),
    (
        "#######\n#######\n#######\n#######\n#######\n#######\n#######",
        {
            (0, 0),
            (0, 1),
            (0, 2),
            (0, 3),
            (0, 4),
            (0, 5),
            (0, 6),
            (1, 0),
            (1, 1),
            (1, 2),
            (1, 3),
            (1, 4),
            (1, 5),
            (1, 6),
            (2, 0),
            (2, 1),
            (2, 2),
            (2, 3),
            (2, 4),
            (2, 5),
            (2, 6),
            (3, 0),
            (3, 1),
            (3, 2),
            (3, 3),
            (3, 4),
            (3, 5),
            (3, 6),
            (4, 0),
            (4, 1),
            (4, 2),
            (4, 3),
            (4, 4),
            (4, 5),
            (4, 6),
            (5, 0),
            (5, 1),
            (5, 2),
            (5, 3),
            (5, 4),
            (5, 5),
            (5, 6),
            (6, 0),
            (6, 1),
            (6, 2),
            (6, 3),
            (6, 4),
            (6, 5),
            (6, 6),
        },
        196,
    ),
    (".....\n.....\n.....\n.....\n.....", set(), 0),
    ("", set(), 0),
]


@pytest.mark.parametrize(
    "input, expected_parse, expected_squares", STRAIGHT_SQUARE_TEST_SETS
)
def test_parse_input(
    input: str, expected_parse: set[tuple[int, int]], expected_squares
):
    result = aoc2026.day3.parse_input(input)
    assert result == expected_parse


@pytest.mark.parametrize(
    "input, expected_parse, expected_squares", STRAIGHT_SQUARE_TEST_SETS
)
def test_count_straight_squares(
    input: str, expected_parse: set[tuple[int, int]], expected_squares
):
    parsed_input = aoc2026.day3.parse_input(input)
    result = aoc2026.day3.count_straight_squares(parsed_input)
    assert result == expected_squares


@pytest.mark.parametrize(
    "input, expected_parse, expected_squares", ROTATED_SQUARE_TEST_SETS
)
def test_count_all_squares(
    input: str, expected_parse: set[tuple[int, int]], expected_squares
):
    parsed_input = aoc2026.day3.parse_input(input)
    result = aoc2026.day3.count_all_squares(parsed_input)
    assert result == expected_squares
