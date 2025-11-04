#!/usr/bin/python3

import sys

def main():
    input = sys.stdin.read()
    print(part1(input))
    print(part2(input))

def part1(input: str) -> int:
    return sum(1 for l in input.split("\n") if l != "" and is_report_safe(l))

def part2(input: str) -> int:
    return sum(1 for l in input.split("\n") if l != "" and is_report_safe2_brute(l))
    # return sum(1 for l in input.split("\n") if l != "" and is_report_safe2(l))

def is_report_safe(report_line: str) -> bool:
    levels = [int(s) for s in report_line.split()]
    is_increasing = levels[1] > levels[0]
    return all(
        1 <= abs(x-y) <= 3 and ((is_increasing and y-x > 0) or (not is_increasing and y-x < 0))
        for x, y in zip(levels, levels[1:]))

# def is_report_safe2(report_line: str) -> bool:
#     levels = [int(s) for s in report_line.split()]
#     is_increasing = levels[1] > levels[0]
#     ignored = 0
#     if is_increasing:
#         for i in range(len(levels)-1):
#             diff = levels[i+1] - levels[i]
#             if diff < 1 or diff > 3:
#                 if i == 0 or i+1 == len(levels)-1 or (ignored == 0 and 1 <= levels[i+1]-levels[i-1] <= 3):
#                     ignored += 1
#                 else:
#                     return False
#     else:
#         for i in range(len(levels)-1):
#             diff = levels[i+1] - levels[i]
#             if diff < -3 or diff > -1:
#                 if i == 0 or i+1 == len(levels)-1 or (ignored == 0 and -3 >= levels[i+1]-levels[i-1] >= -1):
#                     ignored += 1
#                 else:
#                     return False
#     return True

def is_report_safe2_brute(report_line: str) -> bool:
    parts = report_line.split()
    for i in range(len(parts)):
        report_excluding_i = " ".join(p for j, p in enumerate(parts) if j != i)
        if is_report_safe(report_excluding_i):
            return True
    return False

if __name__ == "__main__":
    main()