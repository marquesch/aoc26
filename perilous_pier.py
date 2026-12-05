def solution(puzzle_input: str, part: int):
    total = 0
    for line in puzzle_input.splitlines():
        occupied_pos: dict[int, str] = {}
        unique_colors = set()
        for idx, color in enumerate(line):
            occupied_pos[idx] = color
            unique_colors.add(color)

        for idx in range(len(unique_colors), len(line)):
            ref = 0
            while ref < len(line):
                ...

    return total
