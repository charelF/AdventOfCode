import heapq
from functools import cache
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

def solve_bfs(level, start=None):
    start = start if start else tuple(np.argwhere(level == 3)[0])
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
    while queue:
        # bfs: remove first. dfs: remove last. we want bfs because we are looking for shortest path
        indices, steps = queue.popleft()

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

# works on the sample, but for the actual input, the problem space is too large
# print("part 2 ", product(solve_bfs_multiple(list(get_levels(region))) for region in regions))


# actually
# my approach above is BFS: it works, except the space of possible solutions is too high for some of the inputs
# like here:

#########################################################################
#@....#@....#@..#.#@....#@....#@....#@....#@....#@....#@....#@....#@#...#
#####.#####.#.###.#####.#.###.#.###.#.###.#.#####.###.#.#####.###.#.###.#
#.....#...#.#.#...#.....#.#...#...#.#.#.#.#.#...#.#...#.....#...#.#.....#
#.###.#.###.#.###.#####.#.#.###.#.#.#.#.#.#.#.#.#.#####.###.#.###.#.#####
#...#S#....S#....S#....S#.#..S#.#.#S#.#..S#...#S#....S#.#..S#.#..S#....S#
#########################################################################

# ^ In this level, we have 12 robots, 15 walkable states, we have 15^12 possible states.. too heavy for plain BFS
# so we need something smarter

# dijkstra:
# in this case, dijkstra is the same as BFS, because in our queue, the steps are already sorted by their length
# they are the same, because each step has the same cost
# if steps had different costs, dijkstra would sort according to their cost with a priority queue (heapq)
# while bfs can not do the same as it uses a simple FIFO queue.

# A*
# A* is actually the right canidate here, it uses an additional heuristic to favor states that get closer to the destination
# the heuristic is h we can freely chose it. In this case, a good candidate is how many steps each robots still needs to reach the target


def solve_a_star_multiple(levels):
    # smart: we put these functions inside the function, so the cache is cleared for each region
    # this avoids us creating the lookup table manually!
    @cache
    def dist_to_shelter(level_index, pos):
        return solve_bfs(levels[level_index], pos)

    # good heuristic is to use the distance of the robots thats the most steps aways, so we optimise on bringing them all close
    def compute_h(levels, indices):
        return max(dist_to_shelter(i, pos) for i, (_, pos) in enumerate(zip(levels, indices)))

    start = tuple(tuple(map(int, np.argwhere(level == 3)[0])) for level in levels)
    end = tuple(tuple(map(int, np.argwhere(level == 2)[0])) for level in levels)
    visited = {start}

    # in the queue we store the coordinates and steps required to reach it
    # now that its a*, we need to use a priorityqueue
    # now we store the start, the num steps and the heuristic
    # need to store in order of comparsion left to right for the heapqueue in python
    h = compute_h(levels, start)
    queue = []
    heapq.heappush(queue, (h, 0, start))

    while queue:
        # a*: get the heuristic (can throw it away), the steps and indices
        _, steps, indices = heapq.heappop(queue)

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
            # now we compute the heuristic for this state, we aim to mimise it
            # h = the distance that the robot furthest away needs to walk still
            h = compute_h(levels, vs)

            # and we push the new step count (steps+1)
            new_steps = steps + 1
            heapq.heappush(queue, (new_steps + h, new_steps, vs))

print("part 2 ", product(solve_a_star_multiple(list(get_levels(region))) for region in regions))
