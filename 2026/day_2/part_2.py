import sys
from pathlib import Path
from itertools import permutations

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from helpers import turn_input_into_array
from part_1 import calculate_total_distance_travelled

input_path = Path(__file__).parent / "input2.txt"
part2_input = turn_input_into_array(input_path)

def find_largest_distance(input_array):
    waypoints = ['r', 'o', 'y', 'g', 'b', 'v']

    # Put all r's first
    r_points = ['r'] * input_array.count('r')

    # Sort the remaining waypoints in reverse order
    other_points = [
        point for point in input_array
        if point != 'r'
    ]

    other_points.sort(
        key=waypoints.index,
        reverse=True
    )

    best_route = r_points + other_points
    print("Best route:", best_route)

    return calculate_total_distance_travelled(best_route)


print(find_largest_distance(part2_input))