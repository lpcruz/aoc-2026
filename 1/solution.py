import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from input_parser import parse_ints

ids = parse_ints(Path(__file__).parent / "input.txt")

# part 1
counts = {}

for num in ids:
    counts[num] = counts.get(num, 0) + 1

ranked = sorted(counts.items(), key=lambda item: item[1], reverse=True)
top_3 = ranked[:3]
bottom_3 = ranked[-3:]

total = 1
bottom_total = 1
for id_num, count in bottom_3:
    bottom_total *= id_num
for id_num, count in top_3:
    total *= id_num

print(total)
print(bottom_total)