import sys
from pathlib import Path
import math

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from helpers import find_top_n_frequent_lines

input_path = Path(__file__).parent / "inputs.txt"

top_3 = find_top_n_frequent_lines(input_path, 3)

ids = []
for x in top_3:
    ids.append(int(x[0]))

result = math.prod(ids)

print("Top 3 most frequent lines:", top_3)
print("Product of the top 3 IDs:", result)