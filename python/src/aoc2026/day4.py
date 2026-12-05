import sys


def min_instruction_length(barcode: str) -> int:
    # first attempt
    min_length = len(set(barcode) - {"?"})
    if min_length < 1:  # trivial case: barcode is entirely wildcard
        return 1
    max_length = len(barcode)
    for pattern_length in range(min_length, max_length + 1):
        # initial hypothesis: the first pattern_length letters of the barcode works as the instruction
        pattern = list(barcode[:pattern_length])
        mismatch_found = False
        # examine the hypothesis with subsequent chunks of barcode and update the hypothesized instructions with discovered constraints
        for pattern_chunk_num in range(
            1, max_length // pattern_length + 1
        ):  # skip the first chunk; will always match
            for pattern_offset in range(pattern_length):
                barcode_offset = pattern_chunk_num * pattern_length + pattern_offset
                if barcode_offset >= max_length:
                    break
                u = barcode[barcode_offset]
                v = pattern[pattern_offset]  # maybe this could be done with zip?
                # could the below be refactored with match-case?
                if (
                    u == "?"
                ):  # barcode is wildcard, doesn't matter what's on the pattern
                    continue
                elif (
                    v == "?"
                ):  # color in barcode, but pattern is wildcard. Capture this color in the pattern
                    pattern[pattern_offset] = u
                elif u == v:  # no wildcard, barcode and pattern match
                    continue
                else:  # no wildcard, u and v don't match
                    mismatch_found = True
                    break
            if mismatch_found:
                break
        if not mismatch_found:  # No mismatch found through the entire barcode
            return pattern_length
    return max_length  # does this ever happen?


def min_instruction_length_v2(barcode: str) -> int:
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
            total_instructions += min_instruction_length_v2(raw_input)
        print(f"Total number of instructions: {total_instructions}")
        print(
            f"Total number of instructions in a concatenated single barcode: {min_instruction_length_v2(concatenated_input)}"
        )
