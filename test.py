#!/usr/bin/env python3
import argparse
import json
import sys

import dusty_shed
import foggy_forest
import fulminating_farmland
import perilous_pier

days = {
    1: dusty_shed.solution,
    2: fulminating_farmland.solution,
    3: foggy_forest.solution,
    4: perilous_pier.solution,
}


parser = argparse.ArgumentParser(description="Test solutions AoC 2026")
parser.add_argument("day", help="day number", choices=days.keys(), type=int)
parser.add_argument("part", help="1 for part 1, 2 for part 2", choices=(1, 2), type=int)


def get_test_cases(day, part):
    with open("test_cases.json", "r") as f:
        return json.loads(f.read())[str(day)][str(part)]


if __name__ == "__main__":
    args = parser.parse_args()

    func = days[args.day]
    test_cases = get_test_cases(args.day, args.part)

    success = True
    for i, (case, expected) in enumerate(test_cases, start=1):
        print(f"case {i}: ", end="")
        got = func(case, args.part)
        if expected != got:
            success = False
            print(f"expected {expected}, got {got}")
        else:
            print("ok!")

    if not success:
        print("failed!")
        sys.exit(1)

    print("success!")
    sys.exit(0)
