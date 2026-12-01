"""
Solution to Advent of Code 2026 day 1 part 2
Solved by doing some magic
"""
import time
import sys
from collections import Counter

def solution(input_file):
	with open(input_file,'r') as file:
		entries = file.read()
	entries = entries.strip()

	# Parsing
	entries = entries.splitlines()
	entries = [int(e) for e in entries]
	top = Counter(entries).most_common()
	top.reverse()
	sol, _ = top[0]
	for num, count in top[1:3]:
		sol = sol * num
	return sol


if __name__ == "__main__":
	input_file = sys.argv[1] if len(sys.argv)>1 else 'input.txt'
	start = time.time()
	answer = solution(input_file)
	solution_time = time.time() - start
	print(f"- **Answer**: {answer}")
	print(f"- **Timing**: {solution_time}")
