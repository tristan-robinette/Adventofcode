"""
Solution to Advent of Code 2026 day 3 part 2
Solved by doing some magic
"""
import time
import sys
from itertools import combinations

def dist_sq(p1, p2):
    return (p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2


def is_square(p1, p2, p3, p4) -> bool:
    dists = sorted(dist_sq(a, b) for a, b in combinations([p1, p2, p3, p4], 2))
    return bool((
            dists[0] > 0
            and dists[0] == dists[1] == dists[2] == dists[3]
            and dists[4] == dists[5]
    ))

def solution(input_file):
    with open(input_file, 'r') as file:
        entries = file.read().strip()
    entries = entries.splitlines()

    # Parsing
    positions = []

    sol = 0
    for i, row in enumerate(entries):
        for ix, col in enumerate(row):
            if col == "#":
                positions.append((i, ix))

    trees = set(positions)
    for (r1, c1), (r2, c2) in combinations(positions, 2):
        dr, dc = r2 - r1, c2 - c1
        if dc <= 0:
            continue

        corner3 = (r1 + dc, c1 - dr)
        corner4 = (r2 + dc, c2 - dr)

        if corner3 in trees and corner4 in trees:
            sol += 1
    return sol


if __name__ == "__main__":
	input_file = sys.argv[1] if len(sys.argv)>1 else 'input.txt'
	start = time.time()
	answer = solution(input_file)
	solution_time = time.time() - start
	print(f"- **Answer**: {answer}")
	print(f"- **Timing**: {solution_time}")
