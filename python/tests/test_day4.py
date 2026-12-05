import aoc2026.day4
import pytest

EXAMPLES = [
    ("rgbrgbrgbr", 3),
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("??b?????", 1),
    ("???", 1),
    ("rgb", 3),
    ("rgbgrgbgrgbgr", 4),
    ("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", 16),
]


@pytest.mark.parametrize("input, expected_length", EXAMPLES)
def test_min_instruction_length(input: str, expected_length: int):
    result = aoc2026.day4.min_instruction_length(input)
    assert result == expected_length


@pytest.mark.parametrize("input, expected_length", EXAMPLES)
def test_min_instruction_length_v2(input: str, expected_length: int):
    result = aoc2026.day4.min_instruction_length_v2(input)
    assert result == expected_length
