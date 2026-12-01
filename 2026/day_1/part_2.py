import sys
import math
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from helpers import find_bottom_n_frequent_lines

input_path = Path(__file__).parent / "inputs.txt"

bottom_3 = find_bottom_n_frequent_lines(input_path, 3)

ids = []
for x in bottom_3:
    ids.append(int(x[0]))

result = math.prod(ids)

print("Bottom 3 least frequent lines:", bottom_3)
print("Product of the bottom 3 IDs:", result)