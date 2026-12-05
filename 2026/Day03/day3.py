import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[2]))
from utils.helpers import *

def part1(input_list):
    """ Part 1"""

    # Get first line
    first = input_list[0]

    # Size of matrix, ie first line (column) and all rows
    lx = len(first)
    ly = len(input_list)
    matrix = [[str(x) for x in line] for line in input_list]

    xy_dict = {
        (x, y): matrix[y][x]
        for y in range(len(matrix))
        for x in range(len(matrix[y]))
    }
    
    num_of_squares = 0
    for i in range(lx):
        for j in range(ly):
            
            # Skip non-trees
            if xy_dict[i,j] != '#':
                continue
            
            # Check all possible corners
            for x in range(1,max(lx,ly)):
                if i+x > lx-1 or j+x > ly-1:
                    continue
                if xy_dict[i+x,j] == '#' and xy_dict[i,j+x] == '#' and xy_dict[i+x,j+x] == '#':
                    num_of_squares +=1

    return num_of_squares


def part2(input_list):
    """ Part 2 """
    
    lx = len(input_list[0])
    ly = len(input_list)

    # All trees
    points = [
        (x, y)
        for y in range(ly)
        for x in range(lx)
        if input_list[x, y] == '#'
    ]
    
    def is_square(p):
        # pythagoras theorem for every combination, sorted. then check if 4 first are same, and last is hyp
        d = sorted((a[0]-b[0])**2 + (a[1]-b[1])**2 for a, b in combinations(p, 2))
        return 0 < d[0] == d[3] and d[4] == d[5] == 2*d[0]
    
    return sum(is_square(q) for q in combinations(points, 4))

def already_exist(found, potential):
    return any(potential[0] in item and potential[1] in item and potential[2] in item and potential[3] in item for item in found)

def find_next(lx, ly, xy_dict, not_these): 
    for y in range(ly):
        for x in range(lx):
            if (x,y) in not_these: continue
            if xy_dict[x,y] == "#":
                return x,y
    return -1,-1
                
if __name__ == "__main__":
    run(part1, part2, __file__)
