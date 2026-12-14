"""
--- Day 3: Foggy Forest ---

The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they need the highest quality petrichor possible. The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is natural or artificial.

The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.

That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).

The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

For example, each of these small maps contains one square:

#...#
.....
.....
.....
#...#

.#..#
.....
.....
.#..#
.....

.....
.....
.##..
.##..
.....

#.###
.##.#
##.##
.#.#.
.##.#

These maps each contain two squares:

#..#
.##.
.##.
#..#

#...#
.....
..#.#
.....
#.#.#

#...#..
.......
..#...#
.......
#...#..
.......
..#...#

.##..
.##.#
.....
#.##.
..##.

This map contains 5 squares (four small and one large):

#.#.#
.....
#.#.#
.....
#.#.#

This map contains 30 squares:

#####
#####
#####
#####
#####

Analyze your map of all the trees in the area. How many squares does the map contain?

--- Part Two ---

As you're finishing your analysis, one of the Elves points out that the local afforestation protocols don't actually require that the trees be planted in a grid-aligned way. The resulting squares might be rotated!

Your job is once again to count squares, but now, you'll need to include squares at any rotation. For example, these maps each contain one square:

#...#
.....
.....
.....
#...#

.#...
....#
.....
#....
...#.

..#..
.....
#...#
.....
..#..

....#..
.......
#......
.......
......#
.......
..#....

These maps each contain 6 squares (four small squares, a medium square, and a large square):

#..#..#
.......
.......
#..#..#
.......
.......
#..#..#

..#....
....#..
.#....#
...#...
#....#.
..#....
....#..

This map contains 5 squares:

#.###
.##.#
##.##
.#.#.
.##.#

This map contains 196 squares:

#######
#######
#######
#######
#######
#######
#######

Analyze your map again. Allowing for rotated squares, how many squares does the map contain?
"""

# Get trees in the row ['#', '.', '#', '.', '#'] -> indexes(0,2,4)
# Permutate posible square sides [0,2,4] -> (0,2), (0,4), (2,4)
# Calculate coordinates for each posible tree:
#   Initial row: r
#   Side length: (0,2) -> 2
#   Tree coordinates: ([r,0],[r,2],[r+2,0],[r+2,0])

import sys
from functools import reduce
from operator import sub

def read_input() -> tuple[list[list[str]], int, int]:
    input_str = sys.stdin.read().strip()
    matrix = [list(x) for x in input_str.split("\n")]
    return matrix, len(matrix), len(matrix[0])

def get_tree_indexes(input_str: list[str]) -> list[int]:

    tree_indexes = [i for i,v in enumerate(input_str) if v == '#']
    return tree_indexes

def calculate_squares_coordinates_for_row(trees_indexes: list[int], row_number: int, total_rows: int):

    max_side = total_rows - row_number

    coordinates = []
    for index, value in enumerate(trees_indexes):

        square = []

        for x in trees_indexes[index+1:]:
            
            side = (value, x)
            side_len = reduce(sub, (x,value))
            
            if side_len >= max_side:
                continue

            def _get_row_coordinates(row_coordinate: int, row_number=row_number, side_len=side_len):
                return [(row_number, row_coordinate), (row_number+side_len, row_coordinate)]

            coords = [coord for rc in side for coord in _get_row_coordinates(rc)]

            coordinates.append(coords)

    return coordinates

def calculate_all_posible_squares(input_matrix: list[list[str]]):

    matrix_row_number = len(input_matrix)

    possible_squares = []

    for index, row in enumerate(input_matrix):

        tree_indexes = get_tree_indexes(row)
        square_coordinates = calculate_squares_coordinates_for_row(tree_indexes, index, matrix_row_number)

        possible_squares.extend(square_coordinates)
    
    return possible_squares

def check_number_squares(input_matrix: list[list[str]], possible_squares: list[list[tuple[int, int]]]):

    square_count = 0

    for square in possible_squares:

        square_exists = True
        for row, col in square:
            try:
                if input_matrix[row][col] != "#":
                    square_exists = False
                    break
            except:
                print(row, col)
        if square_exists:
            square_count += 1        

    return square_count 

def main():
    input_list, number_rows, number_columns = read_input()
    # print(input_list)
    possible_squares = calculate_all_posible_squares(input_list)
    # print(possible_squares)
    square_count = check_number_squares(input_list, possible_squares)
    print(square_count)
    return

if __name__ == "__main__":
    print("Day 3: Foggy Forest")
    main()