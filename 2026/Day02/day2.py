import sys
import time
import math
import pathlib
from collections import defaultdict, Counter, deque
from copy import deepcopy

from numpy import sort

PATH="/Users/fredrikburmester/Documents/GitHub/advent-of-code"
DAY=2
INPUT_PATH=f"{PATH}/2026/Day{DAY:02}/input.txt"

sys.path.append(PATH)  
from utils.helpers import *

def part1(input_list):
    """ Part 1"""

    # Initial cursor position is always 'r'
    # All waypoints ordered by distance starting on 1
    waypoints = ['r','o','y','g','b','v']

    tot = 0
    i = 0
    for row in input_list:
        while i < len(row):
            curr = row[i]
            past_curr = row[i-1]
            curr_index = waypoints.index(curr)
            past_index = waypoints.index(past_curr)
            
            dis = 0
            if i == 0:
                dis = 6 if curr == 'r' else curr_index
            elif curr == past_curr:
                dis = 6
            else:
                dis = (curr_index - past_index) % 6
            
            tot = tot + dis
            i += 1
    return tot


def part2(input_list):
    """ Part 2"""
    
    row = input_list[0]
    
    waypoints = ['r','o','y','g','b','v']

    tot = 0
    curr = 'r'
    new_arr = []
    row_arr = list(row)
    
    while len(row_arr) > 1:
        dis = 0
        found = ''
        for letter in row_arr:
            # Find highest distance
            if curr == letter: 
                dis = 6
                found = letter
                break
            
            index = waypoints.index(letter)
            curr_index = waypoints.index(curr)
            dis_new = (index - curr_index) % 6
            
            if dis_new > dis:
                dis = dis_new
                found = letter
        
        row_arr.remove(found)
        new_arr.append(found)
        
        curr = found
    new_arr = new_arr + row_arr
    
    print(part1([new_arr]))
    return tot


def main():
    with open(INPUT_PATH, "r", encoding='UTF-8') as file:
        input_list = [str(line.strip()) for line in file]

    t0 = time.time()
    result = part1(input_list)
    t1 = time.time()
    print(f"\n{bcolors.OKGREEN}{result}{bcolors.ENDC} is the result of part 1.\n{bcolors.OKBLUE}{round(t1-t0, 4)}{bcolors.ENDC} seconds\n")

    t0 = time.time()
    result2 = part2(input_list)
    t1 = time.time()
    print(f"\n{bcolors.OKGREEN}{result2}{bcolors.ENDC} is the result of part 2.\n{bcolors.OKBLUE}{round(t1-t0, 4)}{bcolors.ENDC} seconds\n")


if __name__ == "__main__":
    main()
