# There are lights on a grid (0,0)-(999,999). They can be turned on, turned off, or toggled
# Approach: create a million item grid. create coordinates from numbers. set if condition using on, toggle, or off. Iterate through the grid using the list of coordinates to go through and execute the instruction
import re as regex
import numpy as np
rows,cols = (1000,1000)
light_grid = [[0 for i in range(cols)] for j in range(rows)] # create 1000x1000 matrix
instruction_list = []
with open("D:\\Documents\\CodingandProg\\py\\day6input.txt") as input:
    for line in input:
        coordinates = regex.sub(r'turn on ',"1,",line) #Use regex to create first instruction
        coordinates = regex.sub(r'toggle ',"2,",coordinates)
        coordinates = regex.sub(r'turn off ',"3,",coordinates)
        coordinates = regex.sub(r' through ',",",coordinates) # Get rid of through and replace with delimiter
        coordinates = regex.sub("\n","",coordinates) # clear new line character
        coordinates = [int(x) for x in coordinates.split(",")]
        instruction_list = instruction_list + [coordinates]
def instructions(input,grid):
    for line in input:
        x1 = line[1]
        x = line[1]
        y1 = line[2]
        y = line[2]
        x2 = line[3]
        y2 = line[4]
        while x <= x2 and x>=x1:
            y = line[2]
            while y <= y2 and y >= y1:
                if line[0] == 1:
                    grid[x][y] = 1
                elif line[0] == 2:
                    if grid[x][y] == 1:
                        grid[x][y] = 0
                    else:
                        grid[x][y] = 1
                else:
                    grid[x][y] = 0
                y += 1
            x += 1
    return grid
light_grid = instructions(instruction_list,light_grid)
light_grid = np.sum(light_grid)
print(light_grid)
light_grid = [[0 for i in range(cols)] for j in range(rows)] # create 1000x1000 matrix
def brightness_instructions(input,grid):
    for line in input:
        x1 = line[1]
        x = line[1]
        y1 = line[2]
        y = line[2]
        x2 = line[3]
        y2 = line[4]
        while x <= x2 and x>=x1:
            y = line[2]
            while y <= y2 and y >= y1:
                if line[0] == 1:
                    grid[x][y] += 1
                elif line[0] == 2:
                    grid[x][y] += 2
                else:
                    if grid[x][y] == 0:
                        grid[x][y] = 0
                    else:
                        grid[x][y] -= 1
                y += 1
            x += 1
    return grid
light_grid = brightness_instructions(instruction_list,light_grid)
light_grid = np.sum(light_grid)
print(light_grid)