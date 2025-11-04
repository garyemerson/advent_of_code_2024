#!/usr/bin/python3

import sys
import re
import functools
from typing import List, Tuple, Optional

def main():
    puzzle_input = sys.stdin.read()
    print(part1(puzzle_input))
    part2(puzzle_input)

def part1(puzzle_input: str) -> int:
    # robots, width, height = parse(puzzle_input)[0], 11, 7
    robots, width, height = parse(puzzle_input)[0], 101, 103
    print(robots)
    print(width)
    print(height)
    # return -1
    for i in range(100):
        for i, r in enumerate(robots):
            robots[i] = step(r, width, height)
    print_grid(robots, width, height)
    quad_count = {}
    for r in robots:
        quad = get_quad(r[0], r[1], width, height)
        if quad is None:
            continue
        if quad not in quad_count:
            quad_count[quad] = 0
        quad_count[quad] += 1
    # print(quad_count)
    return functools.reduce(lambda x, y: x*y, quad_count.values())

# print html of every grid state and just eyeball it
def part2(puzzle_input: str):
    html = ""
    robots, width, height = parse(puzzle_input)[0], 101, 103
    print(r"<style> pre {display: inline-block; border: 1px solid black; font-size: 3px; } </style>")
    for i in range(10_000):
        for i, r in enumerate(robots):
            robots[i] = step(r, width, height)
        print("<pre>{}</pre>".format(get_grid_str(robots, width, height)))

def print_grid(robots, width, height):
    print(get_grid_str(robots, width, height))

def get_grid_str(robots, width, height):
    s = ""
    robot_counts = {}
    for x, y, _, _ in robots:
        if (x, y) not in robot_counts:
            robot_counts[(x,y)] = 0
        robot_counts[(x,y)] += 1
    for y in range(height):
        for x in range(width):
            count = robot_counts.get((x,y), 0)
            c = " "
            if count > 9:
                c = "+"
            elif count > 0:
                c = str(count)
            s += c
        s += "\n"
    return s

def get_quad(x: int, y: int, width: int, height: int) -> Optional[int]:
    midx = width // 2
    midy = height // 2
    if x == midx or y == midy:
        return None
    return (int(x>midx), int(y>midy))

def step(
    robot: Tuple[int, int, int, int], width: int, height: int
) -> Tuple[int, int, int, int]:
    x, y, vx, vy = robot
    return ((x+vx)%width, (y+vy)%height, vx, vy)

# example:
#   p=0,4 v=3,-3
#   p=6,3 v=-1,-3
# returns: tuple of:
#   - list of robot traits (x, y, vx, vy)
#   - grid width
#   - grid height
def parse(puzzle_input) -> Tuple[List[Tuple[int, int, int, int]], int, int]:
    lines = puzzle_input.splitlines()
    width = len(lines[0])
    height = len(lines)
    robots = [tuple(int(m) for m in re.findall(r"-?\d+", line)) for line in lines]
    return (robots, width, height)
    # return ([robots[-2]], width, height)

if __name__ == "__main__":
    main()