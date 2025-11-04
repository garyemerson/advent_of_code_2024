#!/usr/bin/python3

import sys
import math
from typing import Tuple, List, Set

def main():
    puzzle_input = sys.stdin.read()
    print(part1(puzzle_input))
    print(part2(puzzle_input))

# for each pair of point that are same freq
#   for each point in pair
#       d = dist between point
#       calculate point away from other d dist
#       if this point is on map then count as antinode
def part1(puzzle_input: str) -> int:
    width = len(puzzle_input.splitlines()[0])
    height = len(puzzle_input.splitlines())
    is_in_bounds = lambda x, y: x >= 0 and x < width and y >=0 and y < height
    antennas = get_antennas(puzzle_input)
    antinodes = set()
    for i, (f1, x1, y1) in enumerate(antennas):
        for j, (f2, x2, y2) in enumerate(antennas[i+1:], start=i+1):
            if f1 != f2:
                continue
            for ax, ay in get_antinodes((x1, y1), (x2, y2)):
                if is_in_bounds(ax, ay):
                    antinodes.add((ax, ay))
    return len(antinodes)

def part2(puzzle_input: str) -> int:
    width = len(puzzle_input.splitlines()[0])
    height = len(puzzle_input.splitlines())
    antennas = get_antennas(puzzle_input)
    antinodes = set()
    for i, (f1, x1, y1) in enumerate(antennas):
        for j, (f2, x2, y2) in enumerate(antennas[i+1:], start=i+1):
            if f1 != f2:
                continue
            antinodes.update(get_antinodes_incl_harmonics((x1, y1), (x2, y2), width, height))
    return len(antinodes)

def get_antinodes(p1: Tuple[int, int], p2: Tuple[int, int]) -> List[Tuple[int, int]]:
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    return [
        (p1[0] - dx, p1[1] - dy),
        (p2[0] + dx, p2[1] + dy),
    ]

def get_antinodes_incl_harmonics(p1: Tuple[int, int], p2: Tuple[int, int], width: int, height: int) -> Set[Tuple[int, int]]:
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    dxdygcd = math.gcd(dx, dy)
    dx //= dxdygcd
    dy //= dxdygcd
    antinodes = set()
    is_in_bounds = lambda x, y: x >= 0 and x < width and y >=0 and y < height
    curr = p1
    while is_in_bounds(curr[0], curr[1]):
        antinodes.add(curr)
        curr = (curr[0]+dx, curr[1]+dy)
    curr = p1
    while is_in_bounds(curr[0], curr[1]):
        antinodes.add(curr)
        curr = (curr[0]-dx, curr[1]-dy)
    return antinodes

# return: list of (freq str, x coord, y coord)
def get_antennas(puzzle_input: str) -> List[Tuple[str, int, int]]:
    antennas = []
    for y, line in enumerate(puzzle_input.splitlines()):
        for x, c in enumerate(line):
            if c != ".":
                antennas.append((c, x, y))
    return antennas

if __name__ == "__main__":
    main()