#!/usr/bin/python3

import sys
from typing import Set, List, Dict, Tuple

DIR_ROW_COL_DIFF = [
    ("up", -1, 0),
    ("right", 0, 1),
    ("down", 1, 0),
    ("left", 0, -1),
]

def main():
    input = sys.stdin.read()
    print(part1(input))
    print(part2(input))

def part1(input: str) -> int:
    obstacles, width, height, row, col = parse_grid(input)
    return len(get_all_pos(row, col, "up", width, height, obstacles))

def part2(input: str) -> int:
    obstacles, width, height, row, col = parse_grid(input)
    all_pos = get_all_pos(row, col, "up", width, height, obstacles)
    new_obstacles = all_pos - {(row, col)}
    loop_obstacles = set()
    for p in new_obstacles:
        if is_loop(row, col, "up", width, height, obstacles.union({p})):
            loop_obstacles.add(p)
    return len(loop_obstacles)

def get_all_pos(row: int, col: int, direction: str, width: int, height: int, obstacles: Set[Tuple[int, int]]) -> Set[Tuple[int, int]]:
    history = {(row, col, direction)}
    while True:
        new = next_pos(row, col, direction, width, height, obstacles)
        if new in history:
            break
        row, col, direction = new
        if row < 0 or row >= height or col < 0 or col >= width:
            break
        history.add(new)
    return {(r, c) for r, c, _ in history}

def is_loop(row: int, col: int, direction: str, width: int, height: int, obstacles: Set[Tuple[int, int]]) -> bool:
    direction = "up"
    history = {(row, col, direction)}
    while True:
        new = next_pos(row, col, direction, width, height, obstacles)
        if new in history:
            return True
        row, col, direction = new
        if row < 0 or row >= height or col < 0 or col >= width:
            return False
        history.add(new)
    raise Exception("unreachable")

# returns: (new row, col, direction)
def next_pos(row: int, col: int, direction: str, width: int, height: int, obstacles: Set[Tuple[int, int]]) -> Tuple[int, int, str]:
    blocked = lambda r, c: (r, c) in obstacles
    i = next(i for i, (d, dr, dr) in enumerate(DIR_ROW_COL_DIFF) if d == direction)
    _, dr, dc = DIR_ROW_COL_DIFF[i]
    if blocked(row+dr, col+dc):
        idx = (i + 1) % len(DIR_ROW_COL_DIFF)
        return (row, col, DIR_ROW_COL_DIFF[idx][0])
    else:
        return (row+dr, col+dc, direction)

# returns: (set of obstactle coords, grid width, grid height, curr row, curr col)
def parse_grid(input: str) -> Tuple[Set[Tuple[int, int]], int, int, int, int]:
    lines = input.split("\n")
    obstacles = set()
    curr_row, curr_col = (-1, -1)
    for row, line in enumerate(lines):
        for col, c in enumerate(line):
            if c == "#":
                obstacles.add((row, col))
            elif c == "^":
                curr_row, curr_col = (row, col)
    return (obstacles, len(lines[0]), len(lines), curr_row, curr_col)

if __name__ == "__main__":
    main()