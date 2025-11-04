#!/usr/bin/python3

import sys
from typing import List

def main():
    input = sys.stdin.read()
    print(part1(input))
    print(part2(input))

def part1(input: str) -> int:
    grid = [l for l in input.split("\n") if l != ""]
    count = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == "X":
                strs = get_all_xmas_strings_from(row, col, grid)
                num = sum(1 for s in strs if s == "XMAS")
                count += num
    return count

def part2(input: str) -> int:
    grid = [l for l in input.split("\n") if l != ""]
    count = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if is_x_of_mas(row, col, grid):
                count += 1
    return count

def is_x_of_mas(row: int, col: int, grid: List[str]) -> bool:
    is_in_bounds = lambda row, col: row >= 0 and row < len(grid) and col >= 0 and col < len(grid[0])
    c = lambda row, col: grid[row][col] if is_in_bounds(row, col) else ""
    down_right_diag = c(row-1, col-1) + c(row, col) + c(row+1, col+1)
    down_left_diag = c(row-1, col+1) + c(row, col) + c(row+1, col-1)
    massam = ["MAS", "SAM"]
    return down_right_diag in massam and down_left_diag in massam

def get_all_xmas_strings_from(row: int, col: int, grid: List[str]) -> List[str]:
    is_in_bounds = lambda row, col: row >= 0 and row < len(grid) and col >= 0 and col < len(grid[0])
    c = lambda row, col: grid[row][col] if is_in_bounds(row, col) else ""
    strs = []
    strs.append(c(row, col)+c(row-1, col)+c(row-2, col)+c(row-3, col))      # up
    strs.append(c(row, col)+c(row-1, col+1)+c(row-2, col+2)+c(row-3, col+3))# diag up right
    strs.append(c(row, col)+c(row, col+1)+c(row, col+2)+c(row, col+3))      # right
    strs.append(c(row, col)+c(row+1, col+1)+c(row+2, col+2)+c(row+3, col+3))# diag down right
    strs.append(c(row, col)+c(row+1, col)+c(row+2, col)+c(row+3, col))      # down
    strs.append(c(row, col)+c(row+1, col-1)+c(row+2, col-2)+c(row+3, col-3))# diag down left
    strs.append(c(row, col)+c(row, col-1)+c(row, col-2)+c(row, col-3))      # left
    strs.append(c(row, col)+c(row-1, col-1)+c(row-2, col-2)+c(row-3, col-3))# diag up left
    return strs

if __name__ == '__main__':
    main()