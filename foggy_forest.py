from typing import Literal


def solution(puzzle_input: str, part: Literal[1, 2]):
    tree_map: set[tuple[int, int]] = set()
    size = 0
    for x, line in enumerate(puzzle_input.splitlines(), start=1):
        size += 1
        for y, char in enumerate(line, start=1):
            if char == "#":
                tree_map.add((x, y))

    total = 0
    for x, y in tree_map:
        for i in range(1, min(size + 1 - x, size + 1 - y)):
            for j in range(i if part == 2 else 1):
                points = {
                    (x + i - j, y + j),
                    (x + i - (2 * j), y + i),
                    (x - j, y + i - j),
                }
                if all(point in tree_map for point in points):
                    total += 1

    return total
