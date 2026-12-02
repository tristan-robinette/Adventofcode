"""
Solution to Advent of Code 2026 day 2 part 2
Solved by doing some magic
"""

import time
import sys


def solution(input_file):
    with open(input_file, 'r') as file:
        entries = file.read()
    entries = entries.strip()
    best_order = "".join(color * entries.count(color) for color in "rvbgyo")
    pattern = "roygbv"
    current_max = 0
    current_index = 0
    sol = 0
    for p in best_order:
        turn = 0
        while p != pattern[current_index]:
            current_index = current_index + 1 if current_index + 1 < len(pattern) else 0
            turn += 1
        sol += turn if turn != 0 else 6
    current_max = max(current_max, sol)
    return current_max


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else 'input.txt'
    start = time.time()
    answer = solution(input_file)
    solution_time = time.time() - start
    print(f"- **Answer**: {answer}")
    print(f"- **Timing**: {solution_time}")