import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from helpers import return_input_from_file_path

input_path = Path(__file__).parent / "input.txt"
part1_input = return_input_from_file_path(input_path).splitlines()
print(part1_input)

example_map = [ ## Contains 2 squares
    "#...#",
    ".....",
    "..#.#",
    ".....",
    "#.#.#"
]

def return_number_of_tree_squares(map_input):
    tree_squares = 0
    height = len(map_input)
    width = len(map_input)

    for row in range(height):
        for column in range(width):
            if map_input[row][column] != '#':
                continue

            for size in range(1, min(height - row, width - column)):
                top_right = map_input[row][column + size]
                bottom_left = map_input[row + size][column]
                bottom_right = map_input[row + size][column + size]

                if (top_right == '#' and
                    bottom_left == '#' and
                    bottom_right == '#'):

                    tree_squares += 1

    return tree_squares


print(return_number_of_tree_squares(example_map))
print(return_number_of_tree_squares(part1_input))