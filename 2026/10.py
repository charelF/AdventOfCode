import numpy as np

input = open("10t").read()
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