from pathlib import Path
from collections import Counter

PATTERN = "roygbv"

input_path = Path(__file__).resolve().parent / "input.txt"
program = input_path.read_text(encoding="utf-8").strip()

def step_to(start_pos: int, target: str) -> tuple[int, int]:

    pos = start_pos
    steps = 0
    while True:
        pos = (pos + 1) % len(PATTERN)
        steps += 1
        if PATTERN[pos] == target:
            return steps, pos

def steps(program: str) -> int:
    remaining = Counter(program)
    pos = 0
    total_distance = 0

    while remaining:
        available = [color for color, count in remaining.items() if count > 0]
        if not available:
            break

        best_color = max(available, key=lambda c: step_to(pos, c)[0])
        steps, pos = step_to(pos, best_color)

        total_distance += steps
        remaining[best_color] -= 1
        if remaining[best_color] == 0:
            del remaining[best_color]
    return total_distance

if __name__ == "__main__":
    input_path = Path(__file__).resolve().parent / "input.txt"
    program = input_path.read_text(encoding="utf-8").strip()
    print(steps(program))