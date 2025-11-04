#!/usr/bin/python3

import sys
import itertools
from typing import List, Set, Tuple

def main():
    puzzle_input = sys.stdin.read()
    print(part1(puzzle_input))
    print(part2(puzzle_input))

def part1(puzzle_input: str) -> int:
    grid = [[int(c) for c in line] for line in puzzle_input.splitlines()]
    score_sum = 0
    for x, y in itertools.product(range(len(grid[0])), range(len(grid))):
        if grid[y][x] == 0:
            trails = find_all_trails_from((x, y), grid)
            end_pos = {t[-1] for t in trails}
            score_sum += len(end_pos)
    return score_sum

def part2(puzzle_input: str) -> int:
    grid = [[int(c) for c in line] for line in puzzle_input.splitlines()]
    score_sum = 0
    for x, y in itertools.product(range(len(grid[0])), range(len(grid))):
        if grid[y][x] == 0:
            trails = find_all_trails_from((x, y), grid)
            score_sum += len(trails)
    return score_sum

# returns: list of trails which are lists of coords
def find_all_trails_from(start: Tuple[int, int], grid: List[List[int]]) -> List[List[Tuple[int, int]]]:
    in_progress = [[start]]
    done = []
    while len(in_progress) > 0:
        new_in_progress = []
        for trail in in_progress:
            for x, y in get_next_steps(trail[-1], grid):
                if grid[y][x] == 9:
                    done.append(trail + [(x, y)])
                else:
                    new_in_progress.append(trail + [(x, y)])
        in_progress = new_in_progress
    return done

def get_next_steps(start: Tuple[int, int], grid: List[List[int]]) -> List[Tuple[int, int]]:
    width = len(grid[0])
    height = len(grid)
    is_in_bounds = lambda x, y: x >=0 and x < width and y >= 0 and y < height
    deltas = [[0, -1], [1, 0], [0, 1], [-1, 0]] # up, right, down, left
    options = [(start[0]+d[0], start[1]+d[1]) for d in deltas]
    return [ (x, y) for x, y in options if is_in_bounds(x, y) and grid[y][x] == grid[start[1]][start[0]]+1]

if __name__ == "__main__":
    main()