#!/usr/bin/python3

import sys
import itertools
from collections import Counter

for ra in range(8):
    print(f"ra {ra} right shifts {ra ^ 5}")

# # for i in itertools.count():
# for j in range(8):
#     for i in range(100_000):
#         # div = i // 2**7
#         # print(f"i {i} {i:03b}, div: {div} {div:03b}")
#         div = i // 2**j
#         shift = i >> j
#         if div != shift:
#             print(f"different: div: {div}, shift: {shift}")

# # eq at ra 35338272713114
# # output(16): 2,4,1,5,7,5,1,0,3,1,7,3,5,1,3,2
# stdin = sys.stdin.read()
# ra_lines = [l for l in stdin.splitlines() if l.startswith("eq at ra")]
# # print(f"len ra_lines: {len(ra_lines)}")
# ras = [int(l.split()[3]) for l in ra_lines]
# # print(ras)
# diffs = [b-a for a, b in zip(ras, ras[1:])]
# # print(diffs)
# # print(len(diffs))
# for i in range(1, len(diffs)):
#     if all(a == b for a, b in zip(diffs, itertools.cycle(diffs[:i]))):
#         print(f"min repeating seq len: {i}")
#         print(diffs[:i+1])
#         break

# count = Counter(stdin.split())
# print(count)
# min_count = min(count.items(), key=lambda i: i[1])
# print(f"min_count: {min_count}")
# # print(f"min {min_key}=>{count[min_key]}")
