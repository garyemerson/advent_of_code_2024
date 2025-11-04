#!/usr/bin/python3

import sys
import re
from typing import List, Iterator, Tuple

def main():
    puzzle_input = sys.stdin.read()
    print(part1(puzzle_input))
    print(part2(puzzle_input))

def part1(puzzle_input: str) -> int:
    result_sum = 0
    for target, operands in get_targets_operands(puzzle_input):
        if is_any_soln(target, operands, include_concat=False):
            result_sum += target
    return result_sum

def part2(puzzle_input: str) -> int:
    result_sum = 0
    for target, operands in get_targets_operands(puzzle_input):
        if is_any_soln(target, operands, include_concat=True):
            result_sum += target
    return result_sum

def get_targets_operands(puzzle_input: str) -> List[Tuple[int, List[int]]]:
    targets_operands = []
    for line in puzzle_input.splitlines():
        parts = list(filter(lambda s: s != "", re.split(":| ", line)))
        target = int(parts[0])
        operands = [int(s) for s in parts[1:]]
        targets_operands.append((target, operands))
    return targets_operands

def is_any_soln(target: int, operands: List[int], include_concat: bool) -> bool:
    return any(r == target for r in compute_all_combos(operands, include_concat))

def compute_all_combos(operands: List[int], include_concat: bool) -> Iterator[int]:
    if len(operands) == 1:
        yield operands[0]
        return
    add = operands[0] + operands[1]
    yield from compute_all_combos([add] + operands[2:], include_concat)
    mul = operands[0] * operands[1]
    yield from compute_all_combos([mul] + operands[2:], include_concat)
    if include_concat:
        concat = int("{}{}".format(*operands[:2]))
        yield from compute_all_combos([concat] + operands[2:], include_concat)

if __name__ == "__main__":
    main()