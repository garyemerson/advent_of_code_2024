#!/usr/bin/python3

import sys

def main():
    input = sys.stdin.read()
    print(part1(input))
    print(part2(input))

def part1(input: str) -> int:
    parts = [int(s) for s in input.split()]
    list1 = sorted(parts[::2])
    list2 = sorted(parts[1::2])
    return sum(abs(x-y) for x, y in zip(list1, list2))

def part2(input: str) -> int:
    parts = [int(s) for s in input.split()]
    list1 = sorted(parts[::2])
    list2 = sorted(parts[1::2])
    list2_counts = {}
    for x in list2:
        if x not in list2_counts:
            list2_counts[x] = 0
        list2_counts[x] += 1
    return sum(list2_counts.get(x, 0) * x for x in list1)

if __name__ == "__main__":
    main()