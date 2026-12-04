"""
Solution to Advent of Code 2026 day 4 part 2
Solved by doing some magic
"""
import time
import sys


def fits(k: int, barcode: str) -> bool:
    slot = {}
    for idx, ch in enumerate(barcode):
        if ch == "?":
            continue
        s = idx % k
        if s in slot and slot[s] != ch:
            return False
        slot[s] = ch
    return True


def min_instructions(barcode: str) -> int:
    for k in range(1, len(barcode) + 1):
        if fits(k, barcode):
            print(k)
            return k
    return len(barcode)


def solution(input_file):
    with open(input_file, 'r') as file:
        entries = file.read()
    # Parsing
    return min_instructions("".join(entries.strip().splitlines()))

if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv)>1 else 'input.txt'
    start = time.time()
    answer = solution(input_file)
    solution_time = time.time() - start
    print(f"- **Answer**: {answer}")
    print(f"- **Timing**: {solution_time}")
