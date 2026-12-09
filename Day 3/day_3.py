from pathlib import Path
from collections import Counter
import math

input_path = Path(__file__).resolve().parent / "input.txt"

with input_path.open("r", encoding="utf-8") as f:
    grid = [str(line.strip()) for line in f if line.strip()]

def part1(grid):
    if not grid:
        return 0

    height = len(grid)
    width = len(grid[0])
    ans = 0

    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            if cell == "#":
                for side in range(1, min(i, j) + 1):
                    if (
                        grid[i - side][j - side] == "#"
                        and grid[i][j - side] == "#"
                        and grid[i - side][j] == "#"
                    ):
                        ans += 1
    return ans

print(part1(grid))
    