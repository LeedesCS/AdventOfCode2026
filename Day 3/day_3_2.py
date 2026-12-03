from pathlib import Path
from collections import Counter
import math

input_path = Path(__file__).resolve().parent / "input.txt"

with input_path.open("r", encoding="utf-8") as f:
    grid = [str(line.strip()) for line in f if line.strip()]

def part2(grid: list[str]) -> int:
    trees = [
        (r, c)
        for r, row in enumerate(grid)
        for c, cell in enumerate(row)
        if cell == '#'
    ]
    tree_set = set(trees)
    count = 0

    for r1, c1 in trees:
        for r2, c2 in trees:
            if (r1, c1) == (r2, c2):
                continue
            dr = r2 - r1
            dc = c2 - c1
            p3 = (r2 - dc, c2 + dr)
            p4 = (r1 - dc, c1 + dr)
            if p3 in tree_set and p4 in tree_set:
                count += 1
    return count // 4

print(part2(grid))