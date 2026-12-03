from pathlib import Path
from collections import Counter
import math

input_path = Path(__file__).resolve().parent / "input.txt"
data = input_path.read_text(encoding="utf-8").strip()
# with input_path.open("r", encoding="utf-8") as f:
    # ids = [str(line.strip()) for line in f if line.strip()]

# print(ids)
pos = 0
total_distance = 0
print(data)


# for target in program:
#     steps = 0
#     while True:
#         pos = (pos + 1) % len(waypoints)
#         steps += 1
#         if waypoints[pos] == target:
#             break
#     total_distance += steps