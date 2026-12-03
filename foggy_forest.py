from typing import Literal


def solution(puzzle_input: str, part: Literal[1, 2]):
    tree_map: set[tuple[int, int]] = set()
    size = 0
    for x, line in enumerate(puzzle_input.splitlines()):
        size += 1
        for y, char in enumerate(line):
            if char == "#":
                tree_map.add((x, y))

    total = 0
    for x, y in tree_map:
        if x == size - 1:
            continue
        for i in range(1, size - y):
            over = x + i + 1 - size if x + i + 1 > size else 0
            if over > min(i, x + 1) or over > 0 and y == size - 1:
                continue
            for j in range(over, min(i, x + 1) if part == 2 else 1):
                points = {
                    (x + i - j, y + j),
                    (x + i - (2 * j), y + i),
                    (x - j, y + i - j),
                }
                if all(point in tree_map for point in points):
                    total += 1

    return total
