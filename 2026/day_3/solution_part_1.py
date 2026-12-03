"""
Solution to Advent of Code 2026 day 3 part 1
Solved by doing some magic
"""
import time
import sys
from itertools import combinations


def solution(input_file):
    with open(input_file) as file:
        rows = file.read().splitlines()

    total = 0
    tree = "#"
    for top, row in enumerate(rows):
        tree_cols = [col for col, cell in enumerate(row) if cell == tree]
        for left, right in combinations(tree_cols, 2):
            bottom = top + (right - left)
            if bottom < len(rows) and rows[bottom][left] == rows[bottom][right] == tree:
                total += 1
    return total

if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else 'input.txt'
    start = time.time()
    answer = solution(input_file)
    solution_time = time.time() - start
    print(f"- **Answer**: {answer}")
    print(f"- **Timing**: {solution_time}")
