import sys


def min_instruction_length(barcode: str) -> int:
    # second attempt, based on grouping every xth character
    for i in range(1, len(barcode) + 1):
        groups = (set(barcode[j::i]) - {"?"} for j in range(i))
        if all(len(group) <= 1 for group in groups):
            return i
    return -1  # something went wrong


if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    total_instructions = 0  # total number of instructions required
    with open(filename, "r") as f:
        concatenated_input = ""
        for line in f:
            raw_input = line.strip()
            concatenated_input += raw_input
            total_instructions += min_instruction_length(raw_input)
        print(f"Total number of instructions: {total_instructions}")
        print(
            f"Total number of instructions in a concatenated single barcode: {min_instruction_length(concatenated_input)}"
        )
