import numpy as np

input = open("10t").read()
regions = input.split("\n\n")

def levels(region):
    region2d = [l.split("\n") for l in region]
    m, n = len(region2d), len(region2d[0])
    maze = np.zeros((m, n))
    mazecount = 0
    for i, l in enumerate(region2d):
        for j, c in enumerate(l):
            if c == ".": maze[i,j] = 1
            elif c == "S": maze[i,j] = 2
            elif c == "@": 
                maze[i,j] = 3
                mazecount += 1

    walls = mazecount + 1
    maze_width = (n - walls) // mazecount

    for maze_index in range(mazecount):
        i_start = (maze_index * maze_width)
        i_end = i_start + maze_width + 1
        j_start = 0
        j_end = -1
        yield maze[i_start:i_end, j_start:j_end]

print(list(levels(regions[0])))


