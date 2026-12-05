import sys


def parse_input(input: str) -> set[tuple[int, int]]:
    result = set()
    for row, line in enumerate(input.splitlines()):
        for col, char in enumerate(line):
            if char == "#":
                result.add((row, col))
    return result


def count_straight_squares(points: set[tuple[int, int]]) -> int:
    result = 0
    for point in points:
        r1, c1 = point
        c2s = [c for r, c in points if r == r1 and c > c1]
        for c2 in c2s:
            vertex_length = c2 - c1
            r2 = r1 + vertex_length
            if (r2, c1) in points and (r2, c2) in points:
                result += 1
    return result


def count_all_squares(points: set[tuple[int, int]]) -> int:
    result = 0
    for point in points:
        r1, c1 = point
        for other_point in [(r, c) for r, c in points if r >= r1 and c > c1]:
            r2, c2 = other_point
            dr = r2 - r1
            dc = c2 - c1
            if (r1 + dc, c1 - dr) in points and (r2 + dc, c2 - dr) in points:
                result += 1
    return result


if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(filename, "r") as f:
        raw_input = f.read().strip()
        parsed_input = parse_input(raw_input)
        print(
            f"There are {count_straight_squares(parsed_input)} straight squares in the input."
        )
        print(
            f"There are {count_all_squares(parsed_input)} squares, straight or rotated, in the input."
        )
