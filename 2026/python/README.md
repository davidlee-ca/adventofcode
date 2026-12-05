# Advent of Code 2026 Python solution

## Try it out

The input data I downloaded from the Advent of Code website are not replicated here. I put them in `input/` directory and reference them in a relative path:

```shell
cd $(git rev-parse --show-toplevel)/python
uv run pytest  # unit test with given examples
uv run src/aoc2026/day1.py ../input/day1.txt
```
