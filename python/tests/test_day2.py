import pytest

import aoc2026.day2

"""
Using ^ to mark the robot's current position, suppose the robot had a program of obbvb:

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
^ initial robot position

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
 ^ robot travels distance 1 to next orange waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    ^ robot travels distance 3 to next blue waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
          ^ robot travels distance 6 to next blue waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
           ^ robot travels distance 1 to next violet waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
                ^ robot travels distance 5 to next blue waypoint
"""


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


"""
A robot with program roygbv would travel a total distance of 11.
A robot with program vbgyor would travel a total distance of 30.
A robot with program vvvvvv would travel a total distance of 35.
"""


@pytest.mark.parametrize(
    "program, expected_distance",
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_get_distance_from_program(program, expected_distance):
    result = aoc2026.day2.get_distance_from_program(program)
    assert result == expected_distance


"""
The program vrvbvg could be rearranged into rvvvbg, a total distance of 33.
"""


@pytest.mark.parametrize(
    "program, revised_program",
    [
        ("vrvbvg", "rvvvbg"),
    ],
)
def test_get_distance_maxxed_program(program, revised_program):
    result = aoc2026.day2.get_distance_maxxed_program(program)
    assert result == revised_program


"""
The program groovyyoyo could be rearranged for a total distance of 55.
The program roygbvroygbvroygbv could be rearranged for a total distance of 103.
"""


@pytest.mark.parametrize(
    "program, expected_distance",
    [("groovyyoyo", 55), ("roygbvroygbvroygbv", 103)],
)
def test_maximized_program_distance(program, expected_distance):
    new_program = aoc2026.day2.get_distance_maxxed_program(program)
    distance = aoc2026.day2.get_distance_from_program(new_program)
    assert distance == expected_distance
