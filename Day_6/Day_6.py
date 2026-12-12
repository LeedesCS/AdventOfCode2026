from pathlib import Path
from collections import Counter
import math

input_path = Path(__file__).resolve().parent / "input.txt"

with input_path.open("r", encoding="utf-8") as f:
    grid = [str(line.strip()) for line in f if line.strip()]

print(grid)