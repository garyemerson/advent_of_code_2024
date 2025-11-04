#!/usr/bin/python3 -B

import sys
from typing import Tuple, List, Set, Iterator

DIR_KEY_POS = {
                "^": (1,0), "A": (2,0),
    "<": (0,1), "v": (1,1), ">": (2,1),
}
POS_DIR_KEY = { v:k for k, v in DIR_KEY_POS.items() }
DIR_TO_DIRKEY = {
                (0,-1): "^", (0,0): "A",
    (-1,0): "<", (0,1): "v", (1,0): ">",
}
KEYPAD_KEY_POS = {
    "7": (0,0), "8": (1,0), "9": (2,0),
    "4": (0,1), "5": (1,1), "6": (2,1),
    "1": (0,2), "2": (1,2), "3": (2,2),
                "0": (1,3), "A": (2,3),
}

def main():
    # puzzle_input = sys.stdin.read()
    # print(part1(puzzle_input))
    paths = list(get_all_paths_for_keypad_code_from("029A", "A"))
    print(f"len: {len(paths)}")
    path_strs = [tuple_list_to_str(p) for p in paths]
    print(f"path_strs: {path_strs}")
    # min_path_len = get_min_path_len_for_keypad_code_double_indirection("0A")
    # print(f"min_path_len: {min_path_len}")

def part1(puzzle_input) -> int:
    codes = puzzle_input.split()
    complexity_sum = 0
    for c in codes[:1]:
        print(f"code: {c}")
        # all_moves = get_all_paths_for_keypad_code_double_indirection(c)
        # smallest_moves = min(all_moves, key=lambda x: len(x))
        # length = len(smallest_moves)
        length = get_min_path_len_for_keypad_code_double_indirection(c)
        code_num = int(c[:-1])
        complexity = length * code_num
        print(f"complexity {length} * {code_num}: {complexity}")
        complexity_sum += complexity
    return complexity_sum

def get_min_path_len_for_keypad_code_double_indirection(code: str) -> int:
    min_path_len = None
    for path1 in get_all_paths_for_keypad_code_from(code, "A"):
        path1_str = tuple_list_to_str(path1)
        # print(f"path1_str: {path1_str}")
        for path2 in get_all_paths_for_dirpad_code_from(path1_str, "A"):
            path2_str = tuple_list_to_str(path2)
            # print(f"  path2_str: {path2_str}")
            for path3 in get_all_paths_for_dirpad_code_from(path2_str, "A"):
                path3_str = tuple_list_to_str(path3)
                # print(f"    path3_str: {path3_str}")
                if min_path_len is None or len(path3) < min_path_len:
                    print(f"found new min of: {len(path3)}")
                    min_path_len = len(path3)
    return min_path_len

def get_all_paths_for_keypad_code_double_indirection(code: str) -> List[str]:
    moves = list(get_all_paths_for_keypad_code_from(code, "A"))
    # print(f"moves: {moves}")
    print(f"moves len: {len(moves)}")
    # ---
    new_moves = []
    for m in moves:
        new_moves.extend(get_all_paths_for_dirpad_code_from(tuple_list_to_str(m), "A"))
    moves = new_moves
    print(f"moves len: {len(moves)}")
    # ---
    new_moves = []
    for m in moves:
        new_moves.extend(get_all_paths_for_dirpad_code_from(tuple_list_to_str(m), "A"))
    moves = new_moves
    print(f"moves len: {len(moves)}")
    min_len = min(len(x) for x in moves)
    max_len = max(len(x) for x in moves)
    print(f"min_len: {min_len}, max_len: {max_len}")
    return moves

# def get_all_paths_for_keypad_code2(code: str) -> List[List[Tuple[int, int]]]:
#     curr = KEYPAD_KEY_POS["A"]
#     all_moves = [[]]
#     for c in code:
#         cpos = KEYPAD_KEY_POS[c]
#         moves = get_paths_from_to_excluding(curr, cpos, {(0,3)})
#         moves = [m+[(0,0)] for m in moves]
#         new_all_moves = []
#         for am in all_moves:
#             for m in moves:
#                 new_all_moves.append(am+m)
#         all_moves = new_all_moves
#         curr = cpos
#     return all_moves

def get_all_paths_for_keypad_code_from(code: str, start_dir_key: str) -> Iterator[List[Tuple[int, int]]]:
    if code == "":
        yield []
        return
    curr = KEYPAD_KEY_POS[start_dir_key]
    for key in code:
        keypos = KEYPAD_KEY_POS[key]
        paths = get_paths_from_to_excluding(curr, keypos, {(0,3)})
        for path in paths:
            for path_rest in get_all_paths_for_keypad_code_from(code[1:], key):
                yield path+[(0,0)]+path_rest
    # return all_moves

def tuple_list_to_str(tlist: List[Tuple[int, int]]) -> str:
    return "".join(DIR_TO_DIRKEY[t] for t in tlist)

# def get_all_paths_for_dirpad_code2(code: str) -> List[List[Tuple[int, int]]]:
#     curr = DIR_KEY_POS["A"]
#     all_moves = [[]]
#     for c in code:
#         cpos = DIR_KEY_POS[c]
#         moves = get_paths_from_to_excluding(curr, cpos, {(0,0)})
#         moves = [m+[(0,0)] for m in moves]
#         new_all_moves = []
#         for am in all_moves:
#             for m in moves:
#                 new_all_moves.append(am+m)
#         all_moves = new_all_moves
#         curr = cpos
#     return all_moves

def get_all_paths_for_dirpad_code_from(code: str, start_dir_key: str) -> Iterator[List[Tuple[int, int]]]:
    if code == "":
        yield []
        return
    curr = DIR_KEY_POS[start_dir_key]
    for key in code:
        keypos = DIR_KEY_POS[key]
        paths = get_paths_from_to_excluding(curr, keypos, {(0,0)})
        for path in paths:
            for path_rest in get_all_paths_for_dirpad_code_from(code[1:], key):
                yield path+[(0,0)]+path_rest
    # return all_moves

def get_paths_from_to_excluding(
    start: Tuple[int, int], end: Tuple[int, int], excluding: Set[Tuple[int, int]]
) -> Iterator[List[Tuple[int, int]]]:
    dx = end[0]-start[0]
    dy = end[1]-start[1]
    # valid_moves = []
    for path in get_paths_for_deltas(dx, dy):
        bad = False
        curr = start
        for dx2, dy2 in path:
            curr = (curr[0]+dx2, curr[1]+dy2)
            if curr in excluding:
                bad = True
                break
        if not bad:
            # valid_moves.append(path)
            yield path
    # return valid_moves

# returns iterator of paths where path is a list of steps represented as tuples
def get_paths_for_deltas(dx: int, dy: int) -> Iterator[List[Tuple[int, int]]]:
    if dx == 0 and dy == 0:
        # return [[]]
        yield []
        return
    # paths = []
    if dx != 0:
        step = 1 if dx < 0 else -1
        subpaths = get_paths_for_deltas(dx+step, dy)
        # paths.extend([(-step,0)]+sm for sm in subpaths)
        for subpath in subpaths:
            yield [(-step,0)]+subpath
    if dy != 0:
        step = 1 if dy < 0 else -1
        # paths.extend([(0,-step)]+m for m in get_paths_for_deltas(dx, dy+step))
        subpaths = get_paths_for_deltas(dx, dy+step)
        for subpath in subpaths:
            yield [(0,-step)]+subpath
    # return paths

if __name__ == "__main__":
    main()