#!/usr/bin/python3

import sys
import functools
from typing import List

def main():
    puzzle_input = sys.stdin.read()
    print(part1(puzzle_input))
    print(part2(puzzle_input))

def part1(puzzle_input: str) -> int:
    stones = puzzle_input.split()
    for _ in range(25):
        blink(stones)
    return len(stones)

def part2(puzzle_input: str) -> int:
    stones = puzzle_input.split()
    count = 0
    for i, s in enumerate(stones):
        # print(f"stone {i}")
        count += count_stones(s, 75)
    return count

@functools.cache
def count_stones(seed_stone: str, blinks: int) -> int:
    if blinks == 0:
        return 1
    count = 0
    stones = [seed_stone]
    blink(stones)
    for s in stones:
        count += count_stones(s, blinks-1)
    return count

def blink(stones: List[str]):
    for i in range(len(stones)-1, -1, -1):
        stone = stones[i]
        if stone == "0":
            stones[i] = "1"
        elif len(stone) % 2 == 0:
            mid = len(stone) // 2
            # stones.insert(i+1, str(int(stone[mid:])))
            stones.append(str(int(stone[mid:])))
            stones[i] = (stone[:mid])
        else:
            stones[i] = str(int(stone) * 2024)

if __name__ == "__main__":
    main()