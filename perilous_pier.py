def solution(puzzle_input: str, part: int):
    if part == 2:
        puzzle_input = "".join(puzzle_input.splitlines())
    total = 0
    for line in puzzle_input.splitlines():
        occupied_pos: dict[int, str] = {}
        unique_colors = set()
        for idx, color in enumerate(line):
            if color == "?":
                continue
            occupied_pos[idx] = color
            unique_colors.add(color)

        res = max(len(unique_colors), 1)
        failed = False
        while res < len(line):
            for pos, color in occupied_pos.items():
                target_pos = pos + res
                failed = False
                while target_pos < len(line):
                    if occupied_pos.get(target_pos, color) != color:
                        failed = True
                        break
                    target_pos += res
                if failed:
                    break
            if not failed:
                break
            res += 1
        total += res

    return total
