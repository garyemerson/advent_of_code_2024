#!/usr/bin/python3

import sys
import functools
import heapq
from dataclasses import dataclass
from typing import List, Set, Tuple, Optional, Dict

DIR_DELTAS = [(0,-1), (1,0), (0,1), (-1,0)] # up, right, down, left

@dataclass
class Dir: name: str; dx: int; dy: int

DIRS = [
    Dir("up", 0, -1),
    Dir("right", 1, 0),
    Dir("down", 0, 1),
    Dir("left", -1, 0),
]

print(f"DIRS: {DIRS}")

def main():
    puzzle_input = sys.stdin.read()
    # print(part1(puzzle_input))
    print(part2(puzzle_input))

def part1(puzzle_input: str) -> int:
    start, end, grid = parse(puzzle_input)
    # print(start, end, grid)
    width, height = (len(grid[0]), len(grid))
    print(f"width, height, x: {width}, {height}, {width*height}")
    # sys.setrecursionlimit(20_000)
    # return get_min_cost_path_dfs(start, end, (1,0), grid, {start})
    # return get_min_cost_bfs(start, end, (1,0), grid)
    dist, path = dijkstra_single(start, end, (1,0), grid, set())
    print(f"path: {path}")
    return dist

def part2(puzzle_input: str) -> int:
    start, end, grid = parse(puzzle_input)
    # print(start, end, grid)
    width, height = (len(grid[0]), len(grid))
    print(f"start: {start}, end: {end}, width: {width}, height: {height}, w*d: {width*height}")
    # dist, path = dijkstra_single(start, end, (1,0), grid, set())
    path_dist, prev = dijkstra_full(start, end, (1,0), grid)
    def get_all_paths_leading_to(path_end):
        if path_end == (*start, 1, 0):
            return [[(*start, 1, 0)]]
        paths = []
        for prv in prev[path_end]:
            paths.extend(p+[path_end] for p in get_all_paths_leading_to(prv))
        return paths
    # for d in DIR_DELTAS:
    #     if (*start,*d) in prev:
    #         print(f"prev of {(*start,*d)}: {prev[(*start,*d)]}")
    all_best_paths = []
    dists_to_end = [path_dist[(*end,*d)] for d in DIR_DELTAS if (*end,*d) in path_dist]
    print(f"dists_to_end: {dists_to_end}")
    min_dist = min(dists_to_end)
    min_ends = [
        (*end,*d) for d in DIR_DELTAS
        if (*end,*d) in path_dist and path_dist[(*end,*d)] == min_dist
    ]
    print(f"min_ends: {min_ends}")
    # ends = [(*end,*d) for d in DIR_DELTAS]
    # for e in ends:
    for e in min_ends:
        # print(f"prev:", prev.get(e, None))
        for path in get_all_paths_leading_to(e):
            all_best_paths.append(path)
            # print(f"path({len(path)}): {path}")
    all_best_path_coords = {(x,y) for path in all_best_paths for x,y,_,_ in path}
    print_grid(grid, all_best_path_coords, width, height)
    return len(all_best_path_coords)
    # return len(set((x,y) for x,y,_,_ in all_best_paths))
    # print(f"dist: {dist}, path: {path}")
    # forbidden_done = set()
    # for i in range(1, len(path)-1):
    #     result = dijkstra_single(start, end, (1,0), grid, {path[i]})
    #     if result is not None and result[0] == dist:
    #         print(f"found another best path")

def print_grid(grid, best_path_coords, width, height):
    for y, line in enumerate(grid):
        for x, c in enumerate(line):
            if (x,y) in best_path_coords:
                print("O", end="")
            else:
                print(grid[y][x], end="")
        print()

def get_min_cost_path_dfs(
    start: Tuple[int, int], 
    end: Tuple[int, int], 
    dir_delta: Tuple[int, int], 
    grid: List[str], 
    seen: Set[Tuple[int, int, int, int]],
) -> Optional[int]:
    @functools.cache
    def get_min_cost_path_inner(start, dir_delta):
        # print(f"inner: {start}, {end}, {dir_delta}", file=sys.stderr)
        if start == end:
            # return (0, [start])
            return 0
        # options = [o for o in get_move_options(start, dir_delta, grid) if (o[0],o[1]) not in seen]
        options = [o for o in get_single_move_options(start, dir_delta, grid) if (o[0],o[1],o[2],o[3]) not in seen]
        # print(f"options from {start} in {dir_delta}: {options}")
        min_cost = None
        for x, y, new_dx, new_dy, step_cost in options:
            seen.add((x,y,new_dx,new_dy))
            # rec_cost = get_min_cost_path_dfs((x,y), end, (new_dx,new_dy), grid, seen)
            rec_cost = get_min_cost_path_inner((x,y), (new_dx,new_dy))
            # if rec_cost is not None and (min_cost is None or (step_cost+rec_cost[0]) < min_cost[0]):
            if rec_cost is not None and (min_cost is None or (step_cost+rec_cost) < min_cost):
                # min_cost = (step_cost + rec_cost[0], [start]+rec_cost[1])
                min_cost = step_cost + rec_cost
            seen.remove((x,y,new_dx,new_dy))
        return min_cost
    return get_min_cost_path_inner(start, dir_delta)

def get_min_cost_bfs(
    start: Tuple[int, int], end: Tuple[int, int], dir_delta: Tuple[int, int], grid: List[str],
) -> Optional[int]:
    queue = [(start, dir_delta, 0, set())] # (coord, dir_delta, cost, seen)
    # seen = set() # tuple (coord, dir_delta)
    min_cost = None
    i = 0
    while len(queue) > 0:
        print(f"wave {i}")
        # print(f"loop: queue({len(queue)}): {queue}")
        new_queue = []
        for curr, (dx,dy), cost, seen in queue:
            seen.add((curr, (dx,dy)))
            if curr == end:
                if min_cost is None or cost < min_cost:
                    min_cost = cost
                continue
            # for opt in get_move_options(curr, (dx,dy), grid):
            for opt in get_single_move_options(curr, (dx,dy), grid):
                if (*opt[:2], *opt[2:4]) not in seen:
                    new_queue.append((opt[:2], opt[2:4], opt[4], set(seen)))
        queue = new_queue
        i += 1
    return min_cost

def dijkstra_single(
    start: Tuple[int, int], 
    end: Tuple[int, int], 
    dir_delta: Tuple[int, int], 
    grid: List[str], 
    forbidden: Tuple[int, int, int, int],
) -> Optional[Tuple[int, List[Tuple[int, int, int, int]]]]:
    queue = [(0, *start, *dir_delta)] # heap of tuple of (dist, x, y, dx, dy)
    path_dist = {}
    prev = {}
    seen = set() # set of tuples (x, y, dx, dy)
    while len(queue) > 0:
        dist, x, y, dx, dy = heapq.heappop(queue)
        # print(f"dijkstra: loop: dist: {dist}, x: {x}, y: {y}, dx: {dx}, dy: {dy}")
        seen.add((x,y,dx,dy))
        if (x,y) == end:
            # if len(queue) > 0 and queue[0][0] == dist:
            #     print("dijkstra: there was another best option")
            revpath = []
            curr = (x,y,dx,dy)
            while curr in prev:
                revpath.append(prev[curr])
                curr = prev[curr]
            return (dist, list(reversed(revpath)))
        for nx, ny, ndx, ndy, step_dist in get_single_move_options((x,y), (dx,dy), grid):
            if (nx,ny,ndx,ndy) not in seen and (nx,ny,ndx,ndy) not in forbidden:
                total_dist = dist+step_dist
                heapq.heappush(queue, (total_dist,nx,ny,ndx,ndy))
                if (nx,ny,ndx,ndy) not in path_dist or total_dist < path_dist[(nx,ny,ndx,ndy)]:
                    path_dist[(nx,ny,ndx,ndy)] = total_dist
                    prev[(nx,ny,ndx,ndy)] = (x,y,dx,dy)
    return None

def dijkstra_full(
    start: Tuple[int, int], end: Tuple[int, int], dir_delta: Tuple[int, int], grid: List[str],
) -> Tuple[
        Dict[Tuple[int, int, int, int], int],
        Dict[Tuple[int, int, int, int], Set[Tuple[int, int, int, int]]],
    ]:
    queue = [(0, *start, *dir_delta)] # heap of tuple of (dist, x, y, dx, dy)
    path_dist = {}
    prev = {} # dict of pos to set of prev pos
    seen = set() # set of tuples (x, y, dx, dy)
    while len(queue) > 0:
        dist, x, y, dx, dy = heapq.heappop(queue)
        # print(f"dijkstra: loop: dist: {dist}, x: {x}, y: {y}, dx: {dx}, dy: {dy}")
        seen.add((x,y,dx,dy))
        for nx, ny, ndx, ndy, step_dist in get_single_move_options((x,y), (dx,dy), grid):
            if (nx,ny,ndx,ndy) in seen:
                continue
            total_dist = dist+step_dist
            heapq.heappush(queue, (total_dist,nx,ny,ndx,ndy))
            if (nx,ny,ndx,ndy) not in path_dist or total_dist < path_dist[(nx,ny,ndx,ndy)]:
                path_dist[(nx,ny,ndx,ndy)] = total_dist
                prev[(nx,ny,ndx,ndy)] = {(x,y,dx,dy)}
            elif total_dist == path_dist[(nx,ny,ndx,ndy)]:
                prev[(nx,ny,ndx,ndy)].add((x,y,dx,dy))
    return (path_dist, prev)

# returns: list of tuples of:
# - x coord
# - y coord
# - new dir delta x
# - new dir delta y
# - cost
def get_move_options(
    curr: Tuple[int, int],
    dir_delta: Tuple[int, int],
    grid: List[str]
) -> List[Tuple[int, int, int, int, int]]:
    is_in_bounds = lambda x, y: x >= 0 and x < len(grid[0]) and y >= 0 and y < len(grid)
    options = []
    x = curr[0]+dir_delta[0]
    y = curr[1]+dir_delta[1]
    if is_in_bounds(x, y) and grid[y][x] != "#":
        options.append((x, y, *dir_delta, 1))
    for dx, dy in (d for d in DIR_DELTAS if d != dir_delta):
        x = curr[0]+dx
        y = curr[1]+dy
        cost = 1001 if abs(dir_delta[0]) != dx else 2001
        if is_in_bounds(x, y) and grid[y][x] != "#":
            options.append((x, y, dx, dy, cost))
    return options

# returns: list of tuple (x, yx, dx, dy, cost)
def get_single_move_options(
    curr: Tuple[int, int],
    dir_delta: Tuple[int, int],
    grid: List[str]
) -> List[Tuple[int, int, int, int, int]]:
    is_in_bounds = lambda x, y: x >= 0 and x < len(grid[0]) and y >= 0 and y < len(grid)
    options = []
    x = curr[0]+dir_delta[0]
    y = curr[1]+dir_delta[1]
    if is_in_bounds(x, y) and grid[y][x] != "#":
        options.append((x, y, *dir_delta, 1))
    i = DIR_DELTAS.index(dir_delta)
    rot_clock = DIR_DELTAS[(i-1)%len(DIR_DELTAS)]
    rot_counter = DIR_DELTAS[(i+1)%len(DIR_DELTAS)]
    options.append((*curr, *rot_clock, 1000))
    options.append((*curr, *rot_counter, 1000))
    return options

# example:
# ###############
# #.......#....E#
# #.#.###.#.###.#
# #.....#.#...#.#
# #.###.#####.#.#
# #.#.#.......#.#
# #.#.#####.###.#
# #...........#.#
# ###.#.#####.#.#
# #...#.....#.#.#
# #.#.#.###.#.#.#
# #.....#...#.#.#
# #.###.#.#.#.#.#
# #S..#.....#...#
# ###############
#
# returns: tuple of:
# - start coord
# - end coord
# - grid
def parse(puzzle_input: str) -> Tuple[Tuple[int, int], Tuple[int, int], List[str]]:
    start = None
    end = None
    for y, line in enumerate(puzzle_input.splitlines()):
        for x, c in enumerate(line):
            if c == "S":
                start = (x,y)
            elif c == "E":
                end = (x,y)
    return (start, end, puzzle_input.splitlines())
    # grid = puzzle_input.splitlines()
    # start = max((l.find("S"),y) for y, l in enumerate(grid))
    # end = max((l.find("E"),y) for y, l in enumerate(grid))
    # return (start, end, grid)

if __name__ == "__main__":
    main()