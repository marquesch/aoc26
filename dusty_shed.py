from typing import Literal


def solution(puzzle_input: str, part: Literal[1, 2]):
    reverse = part == 1

    most_common: dict[int, int] = {}
    for val in puzzle_input.split("\n"):
        num = int(val.strip())
        most_common.setdefault(num, 0)
        most_common[num] += 1

    num_freq = sorted(list(most_common.items()), key=lambda x: x[1], reverse=reverse)

    res = 1
    for i in range(3):
        num, _ = num_freq[i]
        res *= num

    return res
