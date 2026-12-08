import sys


def parse_input(text: str) -> dict:
    parameters = [l.split(": ") for l in text.strip().splitlines()]
    return {k.lower().replace(" ", "_"): v.strip() for k, v in parameters}


def extend_password(password: str, num_step: int) -> str:
    if num_step == 1:
        return password + password[0]
    else:
        return password + password[2 * (num_step - 1) : num_step - 2 : -1]


def extract_password(params: dict) -> str:
    start_offset = int(params["password_start"]) - 1
    end_offset = start_offset + int(params["password_length"])

    step, password = 1, params["seed"]
    while len(password) < end_offset:
        password = extend_password(password, step)
        step += 1
    return password[start_offset:end_offset]


if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "../input/day8.txt"
    with open(filename, "r") as f:
        params = f.read()

    print(f"Part 1: {extract_password(parse_input(params))}")
