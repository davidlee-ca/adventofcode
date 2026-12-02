from io import StringIO

import pytest

import aoc2026.day1

INPUT_DATA = """1
2
2
3
3
3
4
4
4
4
"""

GIVEN_EXAMPLE_INPUT = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


@pytest.mark.parametrize(
    "input_data, mode, expected",
    [
        (INPUT_DATA, aoc2026.day1.Mode.GREATEST, 24),
        (INPUT_DATA, aoc2026.day1.Mode.LEAST, 6),
        (GIVEN_EXAMPLE_INPUT, aoc2026.day1.Mode.GREATEST, 186276),
        (GIVEN_EXAMPLE_INPUT, aoc2026.day1.Mode.LEAST, 193050),
    ],
)
def test_main(input_data, mode, expected):
    result = aoc2026.day1.main(StringIO(input_data), mode=mode)
    assert result == expected
