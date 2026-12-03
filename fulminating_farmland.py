from itertools import chain
from typing import Literal

color_pos = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6,
}


def rearrange(program: str):
    rearranged_colors: dict[str, str] = {
        "r": "",
        "v": "",
        "b": "",
        "g": "",
        "y": "",
        "o": "",
    }
    for color in program:
        rearranged_colors[color] += color
    return chain(*rearranged_colors.values())


def get_dist(initial_color, final_color):
    initial_pos, final_pos = color_pos[initial_color], color_pos[final_color]
    if initial_pos >= final_pos:
        return len(color_pos) + final_pos - initial_pos
    return final_pos - initial_pos


def solution(puzzle_input: str, part: Literal[1, 2]):
    dist = 0
    curr = "r"
    puzzle_input = puzzle_input.strip()
    iterable = puzzle_input if part == 1 else rearrange(puzzle_input)
    for char in iterable:
        dist += get_dist(curr, char)
        curr = char
    return dist
