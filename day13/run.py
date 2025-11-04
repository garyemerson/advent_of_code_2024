#!/usr/bin/python3

import sys
import itertools
import math
from typing import List, Tuple, Iterator
from fractions import Fraction

def main():
    puzzle_input = sys.stdin.read()
    print(part1(puzzle_input))
    print(part2(puzzle_input))

def part1(puzzle_input: str) -> int:
    machines = parse(puzzle_input)
    total_cost = 0
    for machine in machines:
        solutions = get_solutions(*machine)
        total_cost += min(((a*3)+b for a, b in solutions), default=0)
    return total_cost

def part2(puzzle_input: str) -> int:
    machines = parse(puzzle_input, add=10000000000000)
    total_cost = 0
    for i, machine in enumerate(machines):
        a = solve_a(*machine)
        b = solve_b(*machine)
        if a.is_integer() and b.is_integer():
            total_cost += (a * 3) + b
    return total_cost

def get_cost(a: int, b: int):
    return (a * 3) + b

def is_solution(ax, ay, bx, by, tx, ty, a, b):
    total_x = (a * ax) + (b * bx)
    total_y = (a * ay) + (b * by)
    return total_x == tx and total_y == ty

def solve_a(ax, ay, bx, by, tx, ty) -> Fraction:
    num = Fraction(tx) - Fraction(ty*bx, by)
    dem = Fraction(ax) - Fraction(ay*bx, by)
    return num / dem

def solve_b(ax, ay, bx, by, tx, ty) -> Fraction:
    num = Fraction(tx) - Fraction(ty*ax, ay)
    dem = Fraction(bx) - Fraction(by*ax, ay)
    return num / dem

# returns: list of (a presses, b presses)
def get_solutions(
    ax: int, ay: int, bx: int, by: int, target_x: int, target_y: int
) -> List[Tuple[int, int]]:
    solutions = []
    for a, b in itertools.product(range(101), range(101)):
        total_x = (a * ax) + (b * bx)
        total_y = (a * ay) + (b * by)
        if total_x == target_x and total_y == target_y:
            solutions.append((a, b))
    return solutions

# example input:
#   Button A: X+94, Y+34
#   Button B: X+22, Y+67
#   Prize: X=8400, Y=5400
#
#   Button A: X+26, Y+66
#   Button B: X+67, Y+21
#   Prize: X=12748, Y=12176
# returns: list of (ax, ay, bx, by, target_x, target_y)
def parse(puzzle_input: str, add=0) -> List[Tuple[int, int, int, int, int, int]]:
    machines = []
    for machine in puzzle_input.split("\n\n"):
        parts = list(split_all(machine, "+,=\n"))
        ax = int(parts[1])
        ay = int(parts[3])
        bx = int(parts[5])
        by = int(parts[7])
        target_x = int(parts[9])+add
        target_y = int(parts[11])+add
        machines.append((ax, ay, bx, by, target_x, target_y))
    return machines

def split_all(s: str, sep: str) -> Iterator[str]:
    if len(sep) == 0:
        yield s
        return
    for part in s.split(sep[0]):
        yield from split_all(part, sep[1:])

if __name__ == "__main__":
    main()