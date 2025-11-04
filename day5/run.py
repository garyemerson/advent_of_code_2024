#!/usr/bin/python3

import sys
from typing import Dict, List, Set

def main():
    input = sys.stdin.read()
    print(part1(input))
    print(part2(input))

def part1(input: str) -> int:
    rules_part, updates_part = input.split("\n\n")
    befores = parse_rules(rules_part)
    valid_lines = [l for l in updates_part.split() if is_valid_update(l, befores)]
    middle_page_sum = 0
    for line in valid_lines:
        pages = line.split(",")
        assert len(pages) % 2 == 1
        middle = pages[len(pages) // 2]
        middle_page_sum += int(middle)
    return middle_page_sum

def part2(input: str) -> int:
    rules_part, updates_part = input.split("\n\n")
    befores = parse_rules(rules_part)
    correct_orderings = []
    middle_page_sum = 0
    for update_line in updates_part.split():
        if not is_valid_update(update_line, befores):
            pages = update_line.split(",")
            correct_ordering = get_correct_ordering(pages, befores)
            assert len(correct_ordering) % 2 == 1
            middle_page_sum += int(correct_ordering[len(correct_ordering) // 2])
    return middle_page_sum

def get_correct_ordering(pages: List[str], befores: Dict[str, Set[str]]) -> List[str]:
    ready_pages = {p for p in pages if len(pages_needed(p, pages, befores)) == 0}
    correct_ordering = []
    seen = set()
    while len(correct_ordering) < len(pages):
        next_page = ready_pages.pop()
        seen.add(next_page)
        correct_ordering.append(next_page)
        ready_pages.update(p for p in pages if p not in seen and pages_needed(p, pages, befores).issubset(seen))
    return correct_ordering

def pages_needed(page: str, pages: List[str], befores: Dict[str, Set[str]]) -> Set[str]:
    if page not in befores:
        return set()
    return befores[page].intersection(set(pages))

def parse_rules(rules_lines: str) -> Dict[str, Set[str]]:
    befores = {}
    for line in rules_lines.split():
        before, after = line.split("|")
        if after not in befores:
            befores[after] = set()
        befores[after].add(before)
    return befores

def is_valid_update(update_line: str, befores: Dict[str, Set[str]]) -> bool:
    seen = set()
    update_pages = update_line.split(",")
    for page in update_pages:
        need = befores[page].intersection(update_pages) if page in befores else set()
        if any(p not in seen for p in need):
            return False
        seen.add(page)
    return True

if __name__ == '__main__':
    main()
