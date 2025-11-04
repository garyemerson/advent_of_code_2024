#!/usr/bin/python3

import sys
from typing import List, Optional, Tuple
from collections import deque

def main():
    puzzle_input = sys.stdin.read()
    print(part1(puzzle_input))
    print(part2(puzzle_input))

def part1(puzzle_input: str) -> int:
    expanded_map_blocks = get_expanded_map(puzzle_input.strip())
    free_idxs = deque(i for i in range(len(expanded_map_blocks)) if expanded_map_blocks[i] == ".")
    file_block_count = sum(1 for b in expanded_map_blocks if b != ".")
    curr = len(expanded_map_blocks)-1
    while curr >= file_block_count:
        if expanded_map_blocks[curr] != ".":
            next_free = free_idxs.popleft()
            expanded_map_blocks[next_free] = expanded_map_blocks[curr]
            expanded_map_blocks[curr] = "."
        curr -= 1
    return sum(i * int(b) for i, b in enumerate(expanded_map_blocks) if b != ".")

# for each file starting from right to left
#   get the leftmost free index that can fit it
#   swap if less than curr idx
def part2(puzzle_input: str) -> int:
    block_list, block_list_file_id = get_block_and_file_id_lists(puzzle_input.strip())
    files_processed = set()
    num_files = sum(1 for fid in block_list_file_id if fid is not None)
    while len(files_processed) < num_files:
        for i in range(len(block_list)-1, -1, -1):
            block = block_list[i]
            file_id = block_list_file_id[i]
            # assert block != 0
            if block > 0 and file_id not in files_processed:
                free_idx = find_leftmost_free_spot(i, block_list)
                if free_idx is not None and free_idx < i:
                    swap(i, free_idx, block_list, block_list_file_id)
                files_processed.add(file_id)
                break
    # compute checksum
    blocks_read = 0
    checksum = 0
    for i in range(len(block_list)):
        block_size = block_list[i]
        if block_size > 0:
            file_id = block_list_file_id[i]
            for j in range(block_size):
                block_num = blocks_read+j
                checksum += file_id * block_num
        blocks_read += abs(block_size)
    return checksum

def swap(file_idx: int, free_idx: int, block_list: List[int], block_list_file_id: List[int]):
    file_size = block_list[file_idx]
    free_size = abs(block_list[free_idx])
    assert block_list[free_idx] < 0
    assert free_size >= file_size
    assert free_idx < file_idx
    block_list[free_idx] = file_size
    block_list_file_id[free_idx] = block_list_file_id[file_idx]
    block_list[file_idx] = -file_size
    block_list_file_id[file_idx] = None
    if free_size > file_size:
        block_list.insert(free_idx+1, -(free_size-file_size))
        block_list_file_id.insert(free_idx+1, None)

def find_leftmost_free_spot(file_idx: int, block_list: List[int]) -> Optional[int]:
    file_size = block_list[file_idx]
    free_blocks = (i for i, b in enumerate(block_list) if b < 0 and abs(b) >= file_size)
    return next(free_blocks, None)

# returns: tuple of
#   - list of blocks where pos is file block and neg is free block
#   - list of file ids in block list or None if that block is free
def get_block_and_file_id_lists(compact_map: str) -> Tuple[List[int], List[int]]:
    block_list = []
    block_list_file_id = []
    for i, c in enumerate(compact_map):
        if i % 2 == 0: # file
            fid = i // 2
            assert int(c) != 0
            block_list.append(int(c))
            block_list_file_id.append(fid)
        else: # free space
            block_list.append(-int(c))
            block_list_file_id.append(None)
    return (block_list, block_list_file_id)

def get_expanded_map(compact_map: str) -> List[str]:
    expanded_map_blocks = []
    for i, c in enumerate(compact_map):
        if i % 2 == 0: # file
            fid = str(i // 2)
            expanded_map_blocks.extend([fid] * int(c))
        else: # free space
            expanded_map_blocks.extend(["."] * int(c))
    return expanded_map_blocks

if __name__ == "__main__":
    main()