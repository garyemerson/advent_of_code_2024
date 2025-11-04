#!/usr/bin/python3

import sys
import itertools
from typing import List, Set, Tuple

def main():
    puzzle_input = sys.stdin.read()
    print(part1(puzzle_input))
    print(part2(puzzle_input))

def part1(puzzle_input: str) -> int:
    # find all regions with bfs
    # for each region compute perimeter (add up each side not touch same plant)
    # sum area * perimeter
    grid = puzzle_input.splitlines()
    cost = 0
    for r in get_regions(grid):
        area = len(r)
        perimeter = get_perimeter(r, grid)
        cost += area * perimeter
    return cost

def part2(puzzle_input: str) -> int:
    grid = puzzle_input.splitlines()
    cost = 0
    for r in get_regions(grid):
        area = len(r)
        side_count = get_side_count(r, grid)
        cost += area * side_count
    return cost

def get_perimeter(region: Set[Tuple[int, int]], grid: List[str]) -> int:
    is_in_bounds = lambda r, c: r >= 0 and r < len(grid) and c >= 0 and c < len(grid[0])
    count = 0
    for row, col in region:
        neighbors = [(row+dr, col+dc) for dr, dc in [[-1,0], [0,1], [1,0], [0,-1]]]
        count += sum(1 for r, c, in neighbors if not is_in_bounds(r, c) or grid[r][c] != grid[row][col])
    return count

def get_side_count(region: Set[Tuple[int, int]], grid: List[str]) -> int:
    # maintain set of seen coord/side combos
    # for each coord
    #   for each side of that coord
    seen = set() # set of (coord row, coord col, side row delta, side col delta)
    side_dirs = [[-1,0], [0,1], [1,0], [0,-1]]
    side_count = 0
    for row, col in region:
        for dr, dc in side_dirs:
            if (row, col, dr, dc) not in seen:
                side = map_side((row, col), (dr, dc), grid)
                if len(side) > 0:
                    side_count += 1
                for r, c in side:
                    seen.add((r, c, dr, dc))
    return side_count

def map_side(start: Tuple[int, int], side_dir: List[int], grid: List[str]) -> Set[Tuple[int, int]]:
    is_in_bounds = lambda r, c: r >= 0 and r < len(grid) and c >= 0 and c < len(grid[0])
    side_dr, side_dc = side_dir
    neighbor_dr, neighbor_dc = list(reversed([abs(x) for x in side_dir]))
    def is_part_of_side(r, c):
        return (
            is_in_bounds(r, c) and
            grid[r][c] == grid[start[0]][start[1]] and
            (not is_in_bounds(r+side_dr, c+side_dc) or grid[r][c] != grid[r+side_dr][curr[1]+side_dc])
        )
    side = set()
    curr = start
    while is_part_of_side(*curr):
        side.add(curr)
        curr = (curr[0]+neighbor_dr, curr[1]+neighbor_dc)
    curr = start
    while is_part_of_side(*curr):
        side.add(curr)
        curr = (curr[0]-neighbor_dr, curr[1]-neighbor_dc)
    return side

def get_regions(grid: List[str]) -> List[Set[Tuple[int, int]]]:
    regions = []
    seen = set()
    for row, col in itertools.product(range(len(grid)), range(len(grid[0]))):
        if (row, col) not in seen:
            region = map_region((row, col), grid)
            seen.update(region)
            regions.append(region)
    return regions

def map_region(seed: Tuple[int, int], grid: List[str]) -> Set[Tuple[int, int]]:
    is_in_bounds = lambda r, c: r >= 0 and r < len(grid) and c >= 0 and c < len(grid[0])
    def get_neighbors(row, col):
        neighbors = [(row+dr, col+dc) for dr, dc in [[-1,0], [0,1], [1,0], [0,-1]]]
        return [(r, c) for r, c in neighbors if is_in_bounds(r, c) and grid[r][c] == grid[seed[0]][seed[1]]]
    queue = [seed]
    region = {seed}
    while len(queue) > 0:
        row, col = queue.pop()
        neighbors = get_neighbors(row, col)
        queue.extend(n for n in neighbors if n not in region)
        region.update(set(neighbors))
    return region

if __name__ == "__main__":
    main()