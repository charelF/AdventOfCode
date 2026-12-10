import numpy as np
from collections import deque

input = open("10").read()
regions = input.split("\n\n")

def product(iterable, start=1):
    result = start
    for item in iterable:
        result *= item
    return result

def get_levels(region):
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

print(list(get_levels(regions[0])))

def solve_bfs(level):
    start = tuple(np.argwhere(level == 3)[0])
    end = tuple(np.argwhere(level == 2)[0])
    visited = {start}

    # in the queue we store the coordinates and steps required to reach it
    queue = [(start, 0)]
    while queue:
        # bfs: remove first. dfs: remove last. we want bfs because we are looking for shortest path
        (i,j), steps = queue.pop(0)
        if (i,j) == end: return steps
        for nb in [(i+1, j), (i-1, j), (i, j+1), (i, j-1)]:
            if nb in visited: continue
            if level[nb] == 0: continue  # wall
            visited.add(nb)
            queue.append((nb, steps + 1))


print("part 1 ", product(sum(solve_bfs(level) for level in get_levels(region)) for region in regions))


# part 2

def solve_bfs_multiple(levels):
    start = tuple(tuple(map(int, np.argwhere(level == 3)[0])) for level in levels)
    end = tuple(tuple(map(int, np.argwhere(level == 2)[0])) for level in levels)
    visited = {start}

    # in the queue we store the coordinates and steps required to reach it
    queue = deque([(start, 0)])
    last_step = -1
    while queue:
        # bfs: remove first. dfs: remove last. we want bfs because we are looking for shortest path
        indices, steps = queue.popleft()

        if steps > last_step:
            last_step = steps
            print(f"  depth {steps} | queue: {len(queue)} | visited: {len(visited)}")

        if indices == end: return steps  # we are done when they are all at the end
        for ia, ja in [(1,0), (-1, 0), (0, 1), (0, -1)]:
            versions_of_nb = [(i+ia, j+ja) for i,j in indices]  # the same nb addition in all levels
            
            # wall check: in this version, if a robot runs into a wall, we cant discard the neighbour
            # but instead we have to just keep the robot that ran into the wall at its position and the others move
            for idx in range(len(levels)):
                vi, vj = versions_of_nb[idx]
                if levels[idx][vi, vj] == 0:
                    # we keep the robot at its spot by subtracting the previously added ia and ij
                    versions_of_nb[idx] = (vi-ia, vj-ja)

            vs = tuple(versions_of_nb)
            if vs in visited: continue # only if we visited this exact setup we continue
            visited.add(vs)
            queue.append((vs, steps + 1))

# print(solve_bfs_multiple(list(get_levels(regions[1]))))

print("part 2 ", product(solve_bfs_multiple(list(get_levels(region))) for region in regions))