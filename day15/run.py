#!/usr/bin/python3

import sys
from typing import Tuple, List, Set, Optional, Dict

def main():
    puzzle_input = sys.stdin.read()
    print(part1(puzzle_input))
    print(part2(puzzle_input))

def part1(puzzle_input: str) -> int:
    # try move in dir
    # if space free: move
    # elif box in way, look for gap in that dir of line of boxes. if there is one
    #   replace it with box in way
    # else (wall or full line of boxes): do nothing
    curr, boxes, walls, width, height, moves = parse(puzzle_input)
    dir_to_delta = {"^": (0,-1), ">": (1,0), "v": (0,1), "<": (-1,0)}
    for move in moves:
        dx, dy = dir_to_delta[move]
        curr_next = (curr[0]+dx, curr[1]+dy)
        if curr_next not in walls and curr_next not in boxes:
            curr = curr_next
        elif curr_next in boxes and (gap := get_next_gap(curr_next, (dx,dy), boxes, walls)) is not None:
            boxes.remove((curr_next))
            boxes.add(gap)
            curr = curr_next
    # print_grid(boxes, walls, curr, width, height)
    return sum((100*y) + x for x, y in boxes)

def part2(puzzle_input: str) -> int:
    # pushing box up or down:
    #   find all boxes that would be pushed
    #   for each box coord find dist to next gap in push dir
    #   take min of above gaps and that's how far you can move all boxes and robot
    #   need to update box pairs
    # pushing box left or right:
    #   same as part1 but also need to update box pairs

    # if curr next not in walls or boxes: move
    # if curr next in boxes:
    #   do above calc to see max move
    #   if max move > 0: move boxes
    # else: do nothing bc curr next is wall
    curr, boxes, box_pairs, walls, width, height, moves = parse2(puzzle_input)
    dir_to_delta = {"^": (0,-1), ">": (1,0), "v": (0,1), "<": (-1,0)}
    # print_grid2(boxes, box_pairs, walls, curr, width, height)
    for i, move in enumerate(moves):
        dx, dy = dir_to_delta[move]
        curr_next = (curr[0]+dx, curr[1]+dy)
        if curr_next not in boxes and curr_next not in walls:
            curr = curr_next
        elif curr_next in boxes:
            push_boxes = []
            if move in "<>": # move left/right
                push_boxes.extend(get_all_leftright_push_boxes(curr_next, (dx,dy), width, height, boxes, walls))
            else: # move up/down
                push_boxes.extend(get_all_updown_push_boxes(curr_next, (dx,dy), width, height, boxes, box_pairs, walls))
                push_boxes.extend(get_all_updown_push_boxes(box_pairs[curr_next], (dx,dy), width, height, boxes, box_pairs, walls))
            if all(get_next_gap(xy, (dx,dy), boxes, walls) is not None for xy in push_boxes):
                old_boxes = [] # tuple of (x,y)
                new_boxes = [] # tuple of (box x, box y, pair box x, pair box y)
                for i, b in enumerate(push_boxes):
                    old_boxes.append(b)
                    new_box = (b[0]+dx, b[1]+dy, box_pairs[b][0]+dx, box_pairs[b][1]+dy)
                    new_boxes.append(new_box)
                for old in set(old_boxes):
                    del box_pairs[old]
                    boxes.remove(old)
                for i, old in enumerate(old_boxes):
                    new = new_boxes[i]
                    boxes.add((new[0], new[1]))
                    box_pairs[(new[0], new[1])] = (new[2], new[3])
                curr = curr_next
        # print_grid2(boxes, box_pairs, walls, curr, width, height)
    gps_sum = 0
    for b in boxes:
        x = min(b[0], box_pairs[b][0])
        gps_sum += (100*b[1]) + x
    return gps_sum // 2

def get_all_leftright_push_boxes(
    start: Tuple[int, int],
    delta: Tuple[int, int],
    width: int,
    height: int,
    boxes: Set[Tuple[int, int]],
    walls: Set[Tuple[int, int]],
) -> List[Tuple[int, int]]:
    push_boxes = []
    curr = start
    dx, dy = delta
    while curr in boxes:
        push_boxes.append(curr)
        curr = (curr[0]+dx, curr[1]+dy)
    return push_boxes

def get_all_updown_push_boxes(
    start: Tuple[int, int],
    delta: Tuple[int, int],
    width: int,
    height: int,
    boxes: Set[Tuple[int, int]],
    box_pairs: Dict[Tuple[int, int], Tuple[int, int]],
    walls: Set[Tuple[int, int]],
) -> List[Tuple[int, int]]:
    queue = [start]
    push_boxes = []
    dx, dy = delta
    while len(queue) > 0:
        curr = queue.pop()
        push_boxes.append(curr)
        next_pos = (curr[0]+dx, curr[1]+dy)
        if next_pos in boxes:
            queue.append(next_pos)
            queue.append(box_pairs[next_pos])
    return push_boxes

def print_grid(boxes, walls, curr, width, height):
    for y in range(height):
        for x in range(width):
            if (x,y) in boxes:
                print("O", end="")
            elif (x,y) in walls:
                print("#", end="")
            elif (x,y) == curr:
                print("@", end="")
            else:
                print(".", end="")
        print()

def print_grid2(boxes, box_pairs, walls, curr, width, height):
    for y in range(height):
        for x in range(width):
            if (x,y) in boxes:
                if x < box_pairs[(x,y)][0]:
                    print("[", end="")
                else:
                    print("]", end="")
            elif (x,y) in walls:
                print("#", end="")
            elif (x,y) == curr:
                print("@", end="")
            else:
                print(".", end="")
        print()

def get_next_gap(
    start: Tuple[int, int],
    delta: Tuple[int, int],
    boxes: Set[Tuple[int, int]],
    walls: Set[Tuple[int, int]]
) -> Optional[Tuple[int, int]]:
    dx, dy = delta
    curr = start
    while curr not in walls and curr in boxes:
        curr = (curr[0]+dx, curr[1]+dy)
    return curr if curr not in walls else None

# example input:
# ########
# #..O.O.#
# ##@.O..#
# #...O..#
# #.#.O..#
# #...O..#
# #......#
# ########
#
# <^^>>>vv<v>>v<<
#
#
# returns: tuple of:
# - robot position
# - box positions
# - wall positions
# - grid width
# - grid height
# - robot moves
def parse(
    puzzle_input: str
) -> Tuple[Tuple[int, int], Set[Tuple[int, int]], Set[Tuple[int, int]], int, int, List[str]]:
    grid_part, moves_part = puzzle_input.split("\n\n")
    width = len(grid_part.splitlines()[0])
    height = len(grid_part.splitlines())
    walls = set()
    boxes = set()
    curr = None
    for y, line in enumerate(grid_part.splitlines()):
        for x, c in enumerate(line):
            if c == "#":
                walls.add((x,y))
            elif c == "O":
                boxes.add((x,y))
            elif c == "@":
                curr = (x,y)
    moves = [c for c in moves_part if c in "^>v<"]
    return (curr, boxes, walls, width, height, moves)

# returns: tuple of:
# - robot position
# - box positions
# - box pairs
# - wall positions
# - grid width
# - grid height
# - robot moves
def parse2(
    puzzle_input: str
) -> Tuple[Tuple[int, int], Set[Tuple[int, int]], Dict[Tuple[int, int], Tuple[int, int]], Set[Tuple[int, int]], int, int, List[str]]:
    curr, boxes, walls, width, height, moves = parse(puzzle_input)
    new_curr = (curr[0]*2, curr[1])
    new_boxes = set()
    box_pairs = {}
    for x, y in boxes:
        left = (x*2,y)
        right = ((x*2)+1,y)
        new_boxes.add(left)
        new_boxes.add(right)
        box_pairs[left] = right
        box_pairs[right] = left
    new_walls = set()
    for x, y in walls:
        new_walls.add((x*2,y))
        new_walls.add(((x*2)+1,y))
    return (new_curr, new_boxes, box_pairs, new_walls, width*2, height, moves)

if __name__ == "__main__":
    main()