#!/usr/bin/python3

import sys
import re

def main():
    input = sys.stdin.read()
    print(part1(input))
    print(part2(input))

def part1(input: str) -> int:
    matches = re.findall(r"mul\((\d+),(\d+)\)", input)
    return sum(int(x)*int(y) for x, y in matches)

def part2(input: str) -> int:
    matches = re.findall(r"mul\((\d+),(\d+)\)|(do\(\))|(don't\(\))", input)
    mulsum = 0
    enabled = True
    for x, y, do, dont in matches:
        if x != "" and y != "" and enabled:
            mulsum += int(x) * int(y)
        elif do != "":
            enabled = True
        elif dont != "":
            enabled = False
    return mulsum

if __name__ == '__main__':
    main()