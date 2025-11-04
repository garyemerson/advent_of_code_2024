#!/usr/bin/python3 -B

import sys
from dataclasses import dataclass
from typing import Set, List, Dict, Tuple
from collections import Counter

@dataclass(frozen=True)
class Coord:
    x: int
    y: int

def main():
    puzzle_input = sys.stdin.read()
    # print(part1(puzzle_input))
    print(part2(puzzle_input))

def part1(puzzle_input: str) -> int:
    # fn get_path_lengths_from(start, end, seen, can_cheat)
    # find path with no cheating
    # enable cheating and count how many are more than 100 shorter than no cheating path
    pass
    width = len(puzzle_input.splitlines()[0])
    height = len(puzzle_input.splitlines())
    walls = set()
    start = None
    end = None
    for y, line in enumerate(puzzle_input.splitlines()):
        for x, c in enumerate(line):
            if c == "#":
                walls.add(Coord(x=x, y=y))
            elif c == "S":
                start = Coord(x=x, y=y)
            elif c == "E":
                end = Coord(x=x, y=y)
    assert start is not None
    assert end is not None
    # non_wall_coord_count = (width * height) - len(walls)
    # print(f"non_wall_coord_count: {non_wall_coord_count}")
    # path_length = get_only_path_length(start, end, width, height, walls)
    # print(f"path_length: {path_length}")
    path_coord_to_step_num = get_path_coord_to_step_num(start, end, width, height, walls)
    # print(path_coord_to_step_num)
    shorcuts_saving_100 = []
    shorcuts_start_end_saving = []
    for i, start in enumerate(sorted(path_coord_to_step_num.keys(), key=lambda k: path_coord_to_step_num[k])):
        # print(f"start {i} of {len(pcor)}")
        shortcuts = get_shortcuts_from(start, width, height, walls)
        # print(f"shortcuts from {start}: {shortcuts}")
        start_step = path_coord_to_step_num[start]
        for short in shortcuts:
            end_step = path_coord_to_step_num[short]
            # saved = end_step - start_step - 2
            cost = abs(start.x-short.x) + abs(start.y-short.y)
            saved = end_step - start_step - cost
            # print(f"shortcut {start} to {short} saves {saved}")
            shorcuts_start_end_saving.append((start, short, saved))
            # if saved >= 100:
            #     shorcuts_saving_100.append((start, short))
    # TODO NEXT:
    # use new get_shortcuts_from to got thru shortcuts at each path coord and see if actual
    # shortcut (ie to latter step) and saves more than 100
    shortcut_saving_count = Counter(savings for _, _, savings in shorcuts_start_end_saving)
    # print(f"shortcut_saving_count: {shortcut_saving_count}")
    # for savings in sorted(shortcut_saving_count.keys()):
    #     print(f"savings {savings} count: {shortcut_saving_count[savings]}")
    # return len(shorcuts_saving_100)
    return sum(count for savings, count in shortcut_saving_count.items() if savings >= 100)

def part2(puzzle_input: str) -> int:
    width, height, walls, start, end = parse(puzzle_input)
    path_coord_to_step_num = get_path_coord_to_step_num(start, end, width, height, walls)

    start_end_dist = abs(start.x-end.x) + abs(start.y-end.y)
    print(f"start_end_dist: {start_end_dist}")
    print(f"original path length time: {len(path_coord_to_step_num)-1}")

    # non_wall_coord_count = (width * height) - len(walls)
    # print(f"non_wall_coord_count: {non_wall_coord_count}")
    # # path_length = get_only_path_length(start, end, width, height, walls)
    # # print(f"path_length: {path_length}")
    # print(f"path_coord_to_step_num len: {len(path_coord_to_step_num)}")
    # uniq_path_coord = set(path_coord_to_step_num)
    # print(f"uniq_path_coord len: {len(uniq_path_coord)}")
    # return -1

    shorcuts_start_end_saving = []
    count = 0
    seen = set()
    for shortcut_start in sorted(path_coord_to_step_num.keys(), key=lambda k: path_coord_to_step_num[k]):
        coords_in_20 = get_all_coords_reachable_in_20(shortcut_start, width, height, walls)
        unique_shortcut_ends = set(coords_in_20)
        assert len(unique_shortcut_ends) == len(coords_in_20)
        start_step = path_coord_to_step_num[shortcut_start]
        for shortcut_end in coords_in_20:
            assert (shortcut_start,shortcut_end) not in seen
            assert shortcut_end not in walls
            seen.add((shortcut_start,shortcut_end))
            # if not is_wall_between(shortcut_start, shortcut_end, walls):
            #     print(f"no wall between shortcut {shortcut_start} -> {shortcut_end}")
            #     continue
            end_step = path_coord_to_step_num[shortcut_end]
            cost = abs(shortcut_start.x-shortcut_end.x) + abs(shortcut_start.y-shortcut_end.y)
            saved = end_step - start_step - cost
            # print(f"shortcut {shortcut_start} to {shortcut_end} saves {saved}, cost: {cost}")
            shorcuts_start_end_saving.append((shortcut_start, shortcut_end, saved))
            if saved >= 100:
                count += 1
    shortcut_saving_to_count = Counter(savings for _, _, savings in shorcuts_start_end_saving)

    # print(f"shorcuts_start_end_saving len: {len(shorcuts_start_end_saving)}")
    # unique = set((start,end) for start, end, _ in shorcuts_start_end_saving)
    # print(f"unique len: {len(unique)}")

    # print(f"shortcut_saving_to_count: {shortcut_saving_to_count}")
    # for savings in sorted(shortcut_saving_to_count.keys()):
    #     print(f"savings {savings} count: {shortcut_saving_to_count[savings]}")
    print(f"count: {count}")
    return sum(count for savings, count in shortcut_saving_to_count.items() if savings >= 100)

def is_wall_between(start: Coord, end: Coord, walls: Set[Coord]) -> bool:
    xmin = min(start.x, end.x)
    xmax = max(start.x, end.x)
    ymin = min(start.y, end.y)
    ymax = max(start.y, end.y)
    for x in range(xmin, xmax+1):
        for y in range(ymin, ymax+1):
            c = Coord(x=x, y=y)
            if c in walls:
                return True
    return False

def get_shortcuts_from(start: Coord, width: int, height: int, walls: Set[Coord]) -> List[Coord]:
    is_in_bounds = lambda c: c.x > 0 and c.x < width and c.y > 0 and c.y < height
    deltas = [(0,-1), (1,0), (0,1), (-1,0)]
    new_coords = set()
    for dx, dy in deltas:
        if Coord(x=start.x+dx, y=start.y+dy) not in walls:
            continue
        for dx2, dy2 in deltas:
            c = Coord(x=start.x+dx+dx2, y=start.y+dy+dy2)
            if c != start and is_in_bounds(c) and c not in walls:
                new_coords.add(c)
    return list(new_coords)

def get_all_coords_reachable_in_20(start: Coord, width: int, height: int, walls: Set[Coord]) -> List[Coord]:
    is_in_bounds = lambda c: c.x > 0 and c.x < width and c.y > 0 and c.y < height
    coords = []
    xmin = start.x-20
    xmax = start.x+20
    ymin = start.y-20
    ymax = start.y+20
    for x in range(xmin, xmax+1):
        for y in range(ymin, ymax+1):
            dist = abs(start.x-x) + abs(start.y-y)
            c = Coord(x=x, y=y)
            if dist <= 20 and is_in_bounds(c) and c not in walls:
                coords.append(c)
    return coords

def get_only_path_length(start: Coord, end: Coord, width: int, height: int, walls: Set[Coord]) -> int:
    curr = start
    length = 0
    seen = {curr}
    path_coords = [curr]
    path_coord_to_step_num = {curr: 0}
    while curr != end:
        new_coords = [c for c in get_possible_moves(curr, width, height, walls) if c not in seen]
        if len(new_coords) != 1:
            raise Exception(f"expected 1 coord from {curr} but got {len(new_coords)}: {new_coords}")
        length += 1
        curr = new_coords[0]
        path_coords.append(curr)
        path_coord_to_step_num[curr] = length
        seen.add(curr)
    # print(f"path_coords len: {len(path_coords)}")
    return length

def get_path_coord_to_step_num(start: Coord, end: Coord, width: int, height: int, walls: Set[Coord]) -> Dict[Coord, int]:
    curr = start
    length = 0
    seen = {curr}
    path_coords = [curr]
    path_coord_to_step_num = {curr: 0}
    while curr != end:
        new_coords = [c for c in get_possible_moves(curr, width, height, walls) if c not in seen]
        if len(new_coords) != 1:
            raise Exception(f"expected 1 coord from {curr} but got {len(new_coords)}: {new_coords}")
        length += 1
        curr = new_coords[0]
        path_coords.append(curr)
        path_coord_to_step_num[curr] = length
        seen.add(curr)
    return path_coord_to_step_num

def get_possible_moves(start: Coord, width: int, height: int, walls: Set[Coord]) -> List[Coord]:
    is_in_bounds = lambda c: c.x > 0 and c.x < width and c.y > 0 and c.y < height
    deltas = [(0,-1), (1,0), (0,1), (-1,0)]
    new_coords = []
    for dx, dy in deltas:
        c = Coord(x=start.x+dx, y=start.y+dy)
        if is_in_bounds(c) and c not in walls:
            new_coords.append(c)
    return new_coords

def parse(puzzle_input: str) -> Tuple[int, int, Set[Coord], Coord, Coord]:
    width = len(puzzle_input.splitlines()[0])
    height = len(puzzle_input.splitlines())
    walls = set()
    start = None
    end = None
    for y, line in enumerate(puzzle_input.splitlines()):
        for x, c in enumerate(line):
            if c == "#":
                walls.add(Coord(x=x, y=y))
            elif c == "S":
                start = Coord(x=x, y=y)
            elif c == "E":
                end = Coord(x=x, y=y)
    assert start is not None
    assert end is not None
    return (width, height, walls, start, end)

if __name__ == "__main__":
    main()