"""
Solution to Advent of Code 2026 day 5 part 2
Solved by doing some magic
"""
import time
import sys

def apply_button(display: int, btn: str) -> int:
    if btn.startswith('*'):
        return int(btn.strip("*")) * int(display)
    elif btn.startswith('/'):
        return display // int(btn.strip("/"))
    elif "->" in btn:
        left, right = btn.split("->")
        return int(str(display).replace(left, right))
    elif btn == "oct":
        return int(str(oct(int(str(display))))[2:])
    elif btn == "bksp":
        return int(str(display)[:-1]) if len(str(display)) > 1 else 0
    return int(btn) if display == 0 else int(str(display) + btn)

def solution(input_file):
    with open(input_file, 'r') as file:
        entries = file.read()
    entries = entries.strip()

    # Parsing
    entries = entries.splitlines()[0].split()
    entries = [btn.strip("'").strip("[").strip("]") for btn in entries]
    nums = {0}
    current = {0}

    # elegant and pythonic. \_<>_<>_/
    while current:
        next_displays = set()
        for display in current:
            for btn in entries:
                result = apply_button(display, btn)
                if result <= 9999 and result not in nums:
                    nums.add(result)
                    next_displays.add(result)
        current = next_displays
    return sum(nums)


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else 'input.txt'
    start = time.time()
    answer = solution(input_file)
    solution_time = time.time() - start
    print(f"- **Answer**: {answer}")
    print(f"- **Timing**: {solution_time}")
