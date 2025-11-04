#!/usr/bin/python3

import sys
from typing import Tuple, List, Set, Optional

def main():
    puzzle_input = sys.stdin.read()
    print(part1(puzzle_input))
    print(part2(puzzle_input))

def part1(puzzle_input: str) -> Optional[int]:
    bites = [(int(x),int(y)) for x, y in [l.split(",") for l in puzzle_input.splitlines()]]
    # bites_limited = bites[:12]
    # return shortest_path((6,6), 7, 7, bites_limited)
    bites_limited = bites[:1024]
    return shortest_path((70,70), 71, 71, set(bites_limited))

def part2(puzzle_input: str) -> str:
    bites = [(int(x),int(y)) for x, y in [l.split(",") for l in puzzle_input.splitlines()]]
    for i, b in enumerate(bites):
        # print(f"part2: i: {i} / {len(bites)}")
        # path = shortest_path((6,6), 7, 7, set(bites[:i+1]))
        path = shortest_path((70,70), 71, 71, set(bites[:i+1]))
        if path is None:
            return str(b)
    raise Exception("exit never blocked")

def shortest_path(end: Tuple[int, int], width: int, height: int, bites: Set[Tuple[int, int]]) -> Optional[int]:
    step = 0
    queue = {(0,0)}
    visited_to_wave = {}
    seen = set()
    while len(queue) > 0:
        new_queue = set()
        for x,y in queue:
            if (x,y) == end:
                return step
            seen.add((x,y))
            visited_to_wave[(x,y)] = step
            for n in get_neighbors((x,y), width, height):
                if n not in seen and n not in bites:
                    new_queue.add(n)
        queue = new_queue
        step += 1
    # print_grid(width, height, bites, visited_to_wave)
    # raise Exception(f"did not find path to end {end}")
    return None

def print_grid(width, height, bites, visited_to_wave):
    for y in range(height):
        for x in range(width):
            if (x,y) in bites:
                print("#", end="")
            elif (x,y) in visited_to_wave:
                print(visited_to_wave[(x,y)]%10, end="")
            else:
                print(".", end="")
        print()

def get_neighbors(xy: Tuple[int, int], width: int, height: int) -> List[Tuple[int, int]]:
    is_in_bounds = lambda x, y: x >= 0 and x < width and y >= 0 and y < height
    dirs = [(0,-1),(1,0),(0,1),(-1,0)]
    return [(xy[0]+dx,xy[1]+dy) for dx,dy in dirs if is_in_bounds(xy[0]+dx,xy[1]+dy)]

if __name__ == "__main__":
    main()