import numpy as np

input = open("10t").read()
regions = input.split("\n\n")

def levels(region):
    region2d = [l for l in region.split("\n") if l]
    rows, cols = len(region2d), len(region2d[0])
    maze = np.zeros((rows, cols), dtype=int)
    mazecount = 0
    for i, l in enumerate(region2d):
        for j, c in enumerate(l):
            if c == ".": maze[i,j] = 1
            elif c == "S": maze[i,j] = 2
            elif c == "@": 
                maze[i,j] = 3
                mazecount += 1

    walls = mazecount + 1
    maze_width = (cols - walls) // mazecount

    for maze_index in range(mazecount):
        j_start = maze_index * (maze_width + 1)
        j_end = j_start + maze_width + 2
        i_start = 0
        i_end = rows
        yield maze[i_start:i_end, j_start:j_end]

print(list(levels(regions[0])))


