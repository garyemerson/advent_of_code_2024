#!/usr/bin/python3

import os
import contextlib
import itertools
import sys
from typing import List, Callable, Optional, Tuple, Iterator

class CPU:
    ra: int
    rb: int
    rc: int
    ip: int
    output: List[int]
    ops: List[Callable]

    def __init__(self, ra: int, rb: int, rc: int):
        self.ra = ra
        self.rb = rb
        self.rc = rc
        self.ip = 0
        self.output = []
        self.ops = [self.adv, self.bxl, self.bst, self.jnz, self.bxc, self.out, self.bdv, self.cdv]

    def exec_program(self, memory: List[int]):
        while self.ip < len(memory):
            i, o = memory[self.ip:self.ip+2]
            self.ops[i](o)

    def exec_with_output(self, memory: List[int]) -> Iterator[int]:
        while self.ip < len(memory):
            i, o = memory[self.ip:self.ip+2]
            self.ops[i](o)
            if len(self.output) > 0:
                yield self.output.pop()

    def combo(self, operand: int):
        if 0 < operand <= 3:
            return operand
        elif operand == 4:
            return self.ra
        elif operand == 5:
            return self.rb
        elif operand == 6:
            return self.rc
        else:
            raise Exception("invalid combo operand 7")

    def adv(self, operand: int):
        self.ra //= 2**self.combo(operand)
        self.ip += 2
    def bxl(self, operand: int):
        self.rb ^= operand
        self.ip += 2
    def bst(self, operand: int):
        self.rb = self.combo(operand) % 8
        self.ip += 2
    def jnz(self, operand: int):
        if self.ra != 0:
            self.ip = operand
        else:
            self.ip += 2
    def bxc(self, operand: int):
        self.rb ^= self.rc
        self.ip += 2
    def out(self, operand: int):
        self.output.append(self.combo(operand)%8)
        self.ip += 2
    def bdv(operand):
        self.rb = self.ra // 2**self.combo(operand)
        self.ip += 2
    def cdv(self, operand: int):
        self.rc = self.ra // 2**self.combo(operand)
        self.ip += 2

def main():
    puzzle_input = sys.stdin.read()
    print(part1(puzzle_input))
    print(part2(puzzle_input))

def part1(puzzle_input: str) -> str:
    parts = puzzle_input.split()
    ra = int(parts[2])
    rb = int(parts[5])
    rc = int(parts[8])
    memory = [int(s) for s in parts[10].split(",")]
    cpu = CPU(ra, rb, rc)
    cpu.exec_program(memory)
    return ",".join(str(i) for i in cpu.output)

def part2(puzzle_input: str) -> int:
    parts = puzzle_input.split()
    # ra = int(parts[2])
    rb = int(parts[5])
    rc = int(parts[8])
    memory = [int(s) for s in parts[10].split(",")]

    # Program: 2,4,1,5,7,5,1,6,0,3,4,2,5,5,3,0
    ra_to_out = { ra:next(CPU(ra,rb,rc).exec_with_output(memory)) for ra in range(1024) }
    good_ras = []
    for ra, out in ra_to_out.items():
        if out == 2:
            for ra2, out2 in ra_to_out.items():
                if out2 == 4 and (ra >> 3 == (0b1111111 & ra2)):
                    for ra3, out3 in ra_to_out.items():
                        if out3 == 1 and (ra2 >> 3 == (0b1111111 & ra3)):
                            for ra4, out4 in ra_to_out.items():
                                if out4 == 5 and (ra3 >> 3 == (0b1111111 & ra4)):
                                    for ra5, out5 in ra_to_out.items():
                                        if out5 == 7 and (ra4 >> 3 == (0b1111111 & ra5)):
                                            for ra6, out6 in ra_to_out.items():
                                                if out6 == 5 and (ra5 >> 3 == (0b1111111 & ra6)):
                                                    for ra7, out7 in ra_to_out.items():
                                                        if out7 == 1 and (ra6 >> 3 == (0b1111111 & ra7)):
                                                            for ra8, out8 in ra_to_out.items():
                                                                if out8 == 6 and (ra7 >> 3 == (0b1111111 & ra8)):
                                                                    for ra9, out9 in ra_to_out.items():
                                                                        if out9 == 0 and (ra8 >> 3 == (0b1111111 & ra9)):
                                                                            for ra10, out10 in ra_to_out.items():
                                                                                if out10 == 3 and (ra9 >> 3 == (0b1111111 & ra10)):
                                                                                    for ra11, out11 in ra_to_out.items():
                                                                                        if out11 == 4 and (ra10 >> 3 == (0b1111111 & ra11)):
                                                                                            for ra12, out12 in ra_to_out.items():
                                                                                                if out12 == 2 and (ra11 >> 3 == (0b1111111 & ra12)):
                                                                                                    for ra13, out13 in ra_to_out.items():
                                                                                                        if out13 == 5 and (ra12 >> 3 == (0b1111111 & ra13)):
                                                                                                            for ra14, out14 in ra_to_out.items():
                                                                                                                if out14 == 5 and (ra13 >> 3 == (0b1111111 & ra14)):
                                                                                                                    for ra15, out15 in ra_to_out.items():
                                                                                                                        if out15 == 3 and (ra14 >> 3 == (0b1111111 & ra15)):
                                                                                                                            for ra16, out16 in ra_to_out.items():
                                                                                                                                if out16 == 0 and (ra15 >> 3 == (0b1111111 & ra16)):
                                                                                                                                    ra_comb = (ra16 << 45) | (ra15 << 42) | (ra14 << 39) | (ra13 << 36) | (ra12 << 33) | (ra11 << 30) | (ra10 << 27) | (ra9 << 24) | (ra8 << 21) | (ra7 << 18) | (ra6 << 15) | (ra5 << 12) | (ra4 << 9) | (ra3 << 6) | (ra2 << 3) | (ra & 0b111)
                                                                                                                                    good_ras.append(ra_comb)
    return sorted(good_ras)[0]

if __name__ == "__main__":
    with contextlib.suppress(KeyboardInterrupt):
        main()