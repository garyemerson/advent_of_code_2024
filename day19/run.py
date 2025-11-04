#!/usr/bin/python3 -B

import sys
import functools
from typing import List, Iterator

def main():
    puzzle_input = sys.stdin.read()
    print(part1(puzzle_input))
    print(part2(puzzle_input))

def part1(puzzle_input: str) -> int:
    parts = puzzle_input.split("\n\n")
    towels = parts[0].split(", ")
    designs = parts[1].split()
    # return sum(1 for d in in designs if is_design_possible(d, towels))
    count = 0
    for i, d in enumerate(designs):
        # print(f"design {i} / {len(designs)}")
        if is_design_possible(d, towels):
            # print(f"design {d} possible")
            count += 1
        else:
            pass
            # print(f"design {d} NOT possible")
    return count

def part2(puzzle_input: str) -> int:
    parts = puzzle_input.split("\n\n")
    towels = parts[0].split(", ")
    designs = parts[1].split()
    count = 0
    for i, d in enumerate(designs):
        # print(f"design {i} / {len(designs)}")
        design_count = get_num_ways_for_design(d, towels)
        # print(f"design: {d}, design_count: {design_count}")
        count += design_count
    return count

def is_design_possible(design: str, towels: List[str]) -> bool:
    @functools.cache
    def is_design_possible_inner(design: str) -> bool:
        if len(design) == 0:
            return True
        for t in towels:
            if not design.startswith(t):
                continue
            if is_design_possible_inner(design[len(t):]):
                return True
        return False
    return is_design_possible_inner(design)

# def get_ways_for_design_gen(design: str, towels: List[str]) -> Iterator[List[str]]:
#     if len(design) == 0:
#         yield []
#         return
#     for t in towels:
#         if not design.startswith(t):
#             continue
#         for way in get_ways_for_design(design[len(t):], towels):
#             yield [t] + way

def get_num_ways_for_design(design: str, towels: List[str]) -> int:
    @functools.cache
    def get_num_ways_for_design_inner(design: str) -> int:
        if len(design) == 0:
            return 1
        count = 0
        for t in towels:
            if not design.startswith(t):
                continue
            count += get_num_ways_for_design_inner(design[len(t):])
        return count
    return get_num_ways_for_design_inner(design)

def get_ways_for_design(design: str, towels: List[str]) -> List[List[str]]:
    @functools.cache
    def get_ways_for_design_inner(design: str) -> List[List[str]]:
        if len(design) == 0:
            return [[]]
        ways = []
        for t in towels:
            if not design.startswith(t):
                continue
            for way in get_ways_for_design_inner(design[len(t):]):
                ways.append([t] + way)
        return ways
    return get_ways_for_design_inner(design)

if __name__ == "__main__":
    main()