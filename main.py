#!/usr/bin/env python3
import argparse
import os
import sys
import time
from contextlib import contextmanager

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

parser = argparse.ArgumentParser(description="AoC 2026")
parser.add_argument("day", help="day number", choices=days.keys(), type=int)
parser.add_argument("part", help="1 for part 1, 2 for part 2", choices=(1, 2), type=int)
parser.add_argument("-i", "--input", help="stdin input", required=False, type=str)
parser.add_argument("-f", "--file", help="input file path", required=False, type=str)
parser.add_argument("-o", "--output", help="output file", required=False, type=str)
parser.add_argument(
    "-t", "--time", help="time execution", required=False, action="store_true"
)


def read_input(path: str):
    if not os.path.isfile(path):
        print(f"file {path} does not exist")
        sys.exit(1)
    with open(path, mode="r") as f:
        return f.read().strip()


@contextmanager
def time_execution(should_time: bool):
    start = time.perf_counter_ns()
    yield
    time_taken = (time.perf_counter_ns() - start) / (10 ** 3)
    if should_time:
        print(f"time: {time_taken}μs")


if __name__ == "__main__":
    args = parser.parse_args()

    if not any((args.input, args.file)):
        print("pass input as either --input or --file")
        sys.exit(1)

    puzzle_input = args.input.strip() if args.input else read_input(args.file)
    func = days[args.day]

    with time_execution(args.time):
        res = func(puzzle_input, args.part)

    print(res)
    sys.exit(0)
