import sys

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


if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(filename, "r") as f:
        program = f.read().strip()
        print(
            "Starting at a red waypoint, what distance would the program cause the robot to travel?"
        )
        print(get_distance_from_program(program, starting_waypoint="r"))
