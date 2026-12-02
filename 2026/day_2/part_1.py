import sys
from pathlib import Path
import math

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from helpers import turn_input_into_array

input_path = Path(__file__).parent / "input.txt"

part1_input = turn_input_into_array(input_path)

# Take in input from file, work how far robot has travelled.
# ROYGBVROYGBV as a enum and work out the distances between each colour of point
# So R > R would be 6

def calculate_distance_travelled_between_points(point_a, point_b):
    waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
    index_a = waypoints.index(point_a)
    index_b = waypoints.index(point_b)

    if point_a == point_b:
        return 6
    else:
        if index_a < index_b:
            return index_b - index_a
        else:
            return 6 - (index_a - index_b)

def calculate_total_distance_travelled(input_array):
    current_position = 'r'
    total_distance = 0

    for x in input_array:
        distance = calculate_distance_travelled_between_points(
            current_position, x
        )
        total_distance += distance
        current_position = x

    return total_distance

calculate_total_distance_travelled(part1_input)