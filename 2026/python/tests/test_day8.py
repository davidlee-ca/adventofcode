import pytest

from aoc2026.day8 import *

EXAMPLE_INPUT = """Seed: abcde
Password start: 60
Password length: 8
"""

EXAMPLE_PROGRESSION = [
    ("abcde", 1, "abcdea"),
    ("abcdea", 2, "abcdeacb"),
    ("abcdeacb", 3, "abcdeacbedc"),
    ("abcdeacbedc", 4, "abcdeacbedccaed"),
    ("abcdeacbedccaed", 5, "abcdeacbedccaedebcae"),
    ("abcdeacbedccaedebcae", 6, "abcdeacbedccaedebcaecdebca"),
    ("abcdeacbedccaedebcaecdebca", 7, "abcdeacbedccaedebcaecdebcaaccdebc"),
    (
        "abcdeacbedccaedebcaecdebcaaccdebc",
        8,
        "abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb",
    ),
    (
        "abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb",
        9,
        "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde",
    ),
    (
        "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde",
        10,
        "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd",
    ),
    (
        "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd",
        11,
        "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc",
    ),
]


def test_parse_input():
    result = parse_input(EXAMPLE_INPUT)
    assert result == {
        "seed": "abcde",
        "password_start": "60",
        "password_length": "8",
    }


@pytest.mark.parametrize("password, step, expected_result", EXAMPLE_PROGRESSION)
def test_extend_password(password: str, step: int, expected_result: str) -> None:
    result = extend_password(password, step)
    assert result == expected_result


def test_extract_password_full():
    params = parse_input(EXAMPLE_INPUT)
    assert extract_password(params) == "dceacbed"
