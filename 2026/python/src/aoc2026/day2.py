import sys
from collections import Counter

TRACK = "roygbvroygbv"


def get_next_distance(current_waypoint: str, next_waypoint: str) -> int:
    current_position = TRACK.find(current_waypoint)
    next_position = TRACK.find(next_waypoint, current_position + 1)
    return next_position - current_position


def get_distance_from_program(program: str, starting_waypoint: str = "r") -> int:
    travelled_distance = 0
    current_waypoint = starting_waypoint
    for next_waypoint in program:
        travelled_distance += get_next_distance(current_waypoint, next_waypoint)
        current_waypoint = next_waypoint
    return travelled_distance


def get_distance_maxxed_program(program: str) -> str:
    # Assume we're starting from a red waypoint
    maximizing_sequence = TRACK[6:0:-1]
    waypoint_count = Counter(program)
    maximized_program = ""
    for waypoint in maximizing_sequence:
        maximized_program += waypoint * waypoint_count[waypoint]
    return maximized_program


if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(filename, "r") as f:
        program = f.read().strip()
        print(
            "Starting at a red waypoint, what distance would the program cause the robot to travel?"
        )
        print(get_distance_from_program(program))
        print(
            "Starting at a red waypoint, what distance would the rearranged program cause the robot to travel?"
        )
        print(get_distance_from_program(get_distance_maxxed_program(program)))
