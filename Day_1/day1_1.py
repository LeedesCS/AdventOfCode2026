from pathlib import Path
from collections import Counter
import math

input_path = Path(__file__).resolve().parent / "input.txt"

with input_path.open("r", encoding="utf-8") as f:
    ids = [int(line.strip()) for line in f if line.strip()]

counting = Counter(ids)
frequency = counting.most_common()
least_three = frequency[-3:]
# print(frequency)

result = least_three[0][0] * least_three[1][0] * least_three[2][0]

top_ids = [id_val for id_val, _ in least_three]
resultV2 = math.prod(top_ids)

print(result)
print(resultV2)
