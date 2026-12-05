"""
Helpers for Advent of Code.

Running:
    run(part1, part2, __file__)    reads input.txt next to the solution and times both parts
                                   `python dayN.py e`         -> uses example.txt
                                   `python dayN.py some.txt`  -> uses that file

Parsing:
    ints(s)             all integers in a string (handles negatives)
    blocks(lines)       split lines into groups separated by blank lines
    grid(lines)         {(x, y): char} dict
    grid_size(lines)    (width, height)

Grids:
    DIRS4, DIRS8        direction offsets (dx, dy)
    adj4(p), adj8(p)    neighbouring points, unbounded
    neighbours_4/8      neighbours in a list-matrix or dict, bounded
    manhattan(a, b)
    print_grid(d)       print a dict/set of points

Output:
    bcolors             ANSI colour codes

`from utils.helpers import *` also brings in the usual stdlib suspects
(heapq, math, re, Counter, defaultdict, deque, cache, combinations, ...).
"""
import heapq
import math
import re
import sys
import time
from collections import Counter, defaultdict, deque
from copy import deepcopy
from functools import cache
from itertools import combinations, permutations, product
from pathlib import Path
from typing import Callable, Iterable, Union

__all__ = [
    "heapq", "math", "re", "Counter", "defaultdict", "deque", "deepcopy",
    "cache", "combinations", "permutations", "product",
    "run", "ints", "blocks", "grid", "grid_size",
    "DIRS4", "DIRS8", "adj4", "adj8", "in_bounds", "manhattan",
    "neighbours_4", "neighbours_8", "min_max_of_set",
    "print_grid", "print_dict", "print_dict_full", "bcolors",
]


class bcolors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


# --------------------------------------------------------------------------- #
# Running
# --------------------------------------------------------------------------- #

def _input_path(solution_file: str) -> Path:
    """input.txt next to the solution, example.txt with `e`, or an explicit path."""
    folder = Path(solution_file).resolve().parent
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg is None:
        return folder / "input.txt"
    if arg in ("e", "ex", "example", "-e"):
        return folder / "example.txt"
    return Path(arg) if Path(arg).is_absolute() else folder / arg


def run(part1: Callable, part2: Callable, solution_file: str) -> None:
    """Read the input, run both parts and print results with timings."""
    path = _input_path(solution_file)
    if not path.exists() or path.stat().st_size == 0:
        print(f"{bcolors.FAIL}No input in {path}{bcolors.ENDC}")
        return

    lines = path.read_text(encoding="utf-8").rstrip("\n").split("\n")
    print(f"{bcolors.HEADER}{path.name}{bcolors.ENDC} ({len(lines)} lines)")

    for n, part in ((1, part1), (2, part2)):
        t0 = time.perf_counter()
        result = part(lines)
        dt = time.perf_counter() - t0
        print(f"Part {n}: {bcolors.OKGREEN}{result}{bcolors.ENDC}  "
              f"{bcolors.OKBLUE}({dt:.4f}s){bcolors.ENDC}")


# --------------------------------------------------------------------------- #
# Parsing
# --------------------------------------------------------------------------- #

def ints(s: str) -> list:
    """All integers in a string: ints('x=-3, y=12') -> [-3, 12]"""
    return [int(x) for x in re.findall(r"-?\d+", s)]


def blocks(lines: list) -> list:
    """Split a list of lines into groups separated by blank lines."""
    groups, current = [], []
    for line in lines:
        if line.strip() == "":
            if current:
                groups.append(current)
            current = []
        else:
            current.append(line)
    if current:
        groups.append(current)
    return groups


def grid(lines: list, cast: Callable = str) -> dict:
    """{(x, y): value} for every character. Use cast=int for digit grids."""
    return {(x, y): cast(c) for y, line in enumerate(lines) for x, c in enumerate(line)}


def grid_size(lines: list) -> tuple:
    """(width, height) of a list of lines."""
    return len(lines[0]), len(lines)


# --------------------------------------------------------------------------- #
# Grids and points
# --------------------------------------------------------------------------- #

DIRS4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # right, down, left, up
DIRS8 = DIRS4 + [(1, 1), (-1, 1), (-1, -1), (1, -1)]


def adj4(p: tuple) -> list:
    x, y = p
    return [(x + dx, y + dy) for dx, dy in DIRS4]


def adj8(p: tuple) -> list:
    x, y = p
    return [(x + dx, y + dy) for dx, dy in DIRS8]


def in_bounds(p: tuple, width: int, height: int) -> bool:
    return 0 <= p[0] < width and 0 <= p[1] < height


def manhattan(a: tuple, b: tuple) -> int:
    return sum(abs(i - j) for i, j in zip(a, b))


def _bounded_neighbours(m: Union[list, dict], x, y, dirs) -> list:
    if not isinstance(m, (list, dict)):
        raise TypeError("neighbours only works with list or dict")
    if len(m) == 0:
        raise ValueError("empty input")

    if isinstance(m, list):
        def ok(p):
            return 0 <= p[0] < len(m[0]) and 0 <= p[1] < len(m)
    else:
        min_x, max_x, min_y, max_y = min_max_of_set(m)

        def ok(p):
            return min_x <= p[0] <= max_x and min_y <= p[1] <= max_y

    return [p for p in ((x + dx, y + dy) for dx, dy in dirs) if ok(p)]


def neighbours_4(m: Union[list, dict], x, y) -> list:
    """Up/down/left/right neighbours of (x, y) inside a list-matrix or point dict."""
    return _bounded_neighbours(m, x, y, DIRS4)


def neighbours_8(m: Union[list, dict], x, y) -> list:
    """All 8 neighbours of (x, y) inside a list-matrix or point dict."""
    return _bounded_neighbours(m, x, y, DIRS8)


def min_max_of_set(points: Iterable) -> list:
    """[min_x, max_x, min_y, max_y] of a collection of (x, y) points."""
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    return [min(xs), max(xs), min(ys), max(ys)]


# --------------------------------------------------------------------------- #
# Printing
# --------------------------------------------------------------------------- #

def print_grid(d: Union[dict, set], empty: str = ".", full: bool = False) -> None:
    """Print a dict {(x, y): value} or a set of points ('#').
    full=True starts at (0, 0) instead of the smallest coordinate."""
    if not d:
        print("(empty)")
        return
    min_x, max_x, min_y, max_y = min_max_of_set(d)
    if full:
        min_x, min_y = min(0, min_x), min(0, min_y)
    for y in range(min_y, max_y + 1):
        row = []
        for x in range(min_x, max_x + 1):
            if isinstance(d, (set, frozenset)):
                row.append("#" if (x, y) in d else empty)
            else:
                row.append(str(d.get((x, y), empty)))
        print("".join(row))


def print_dict(d: Union[dict, defaultdict, set]) -> None:
    """Old name for print_grid."""
    print_grid(d)


def print_dict_full(d: Union[dict, defaultdict, set]) -> None:
    """Old name for print_grid(full=True)."""
    print_grid(d, full=True)
