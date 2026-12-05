import heapq
import math
import re
import sys
from collections import Counter, defaultdict, deque
from copy import deepcopy
from functools import cache
from itertools import combinations, permutations, product
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from utils.helpers import *  # noqa: E402,F403


def part1(lines):
    # nums  = [int(l) for l in lines]
    # rows  = [ints(l) for l in lines]
    # g     = grid(lines)              # {(x, y): ch}
    # w, h  = grid_size(lines)
    # parts = blocks(lines)            # groups split on blank lines
    return 0


def part2(lines):
    return 0


if __name__ == "__main__":
    run(part1, part2, __file__)  # `python dayx.py e` runs example.txt
