from pathlib import Path

PATTERN = "roygbv"

input_path = Path(__file__).resolve().parent / "input.txt"
program = input_path.read_text(encoding="utf-8").strip()

pos = 0              # starts at 'r' (index 0)
total_distance = 0

for command in program:
    steps = 0
    while True:
        pos = (pos + 1) % len(PATTERN)
        steps += 1
        if PATTERN[pos] == command:
            break
    total_distance += steps

print(total_distance)