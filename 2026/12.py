input = open("12t").read()
from collections import deque
import numpy as np
from functools import cache

rooms = input.split("\n\n\n")
rec = {}
mun = {}
for room in rooms:
    name, r, m = room.split("\n\n")
    name = name[6]
    rec[name] = r
    mun[name] = m

@cache
def solve_mun_room_bfs(room, start, end):
    if start == end: return 0
    m = len(room)
    n = len(room[0])
    # because each step is same weight, bfs == dijkstra
    # for bfs, we just use a FIFO queue and visited set
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        coords, steps = queue.popleft()
        if coords == end: return steps
        nbs = [(coords[0] + a[0], coords[1] + a[1]) for a in [(1,0), (-1, 0), (0, 1), (0, -1)]]
        # skip nbs which were already seen, leave the room, or run into walls
        for nb in nbs:
            i,j = nb
            if nb in visited: continue
            if i < 0 or j < 0 or i >= m or j >= n: continue
            if room[i][j] == "#": continue
            visited.add(nb)
            queue.append((nb, steps + 1))
    return -1

# transforms mundane room to distance matrix
def mun2matrix(mun):
    # dist matrix is as follows: N E S W
    dist = np.zeros((4,4))
    room = mun.split("\n")
    m = len(room)
    n = len(room[0])
    #        north      east         south        west
    doors = [(0, n//2), (m//2, n-1), (m-1, n//2), (m//2, 0)]
    # in this puzzel, in all inputs, conveniently, all doors are always in the middle of each side
    for i, start in enumerate(doors):
        for j, end in enumerate(doors):
            dist[i,j] = solve_mun_room_bfs(room, start, end)
    return dist


@cache
def solve_rec_room_dijkstra(room, start, end):
    # if start == end: return 0
    # m = len(room)
    # n = len(room[0])
    # # steps dont have the same weight, so we use dijkstra
    # # because each step is same weight, bfs == dijkstra
    # # for bfs, we just use a FIFO queue and visited set
    # queue = deque([(start, 0)])
    # visited = {start}
    # while queue:
    #     coords, steps = queue.popleft()
    #     if coords == end: return steps
    #     nbs = [(coords[0] + a[0], coords[1] + a[1]) for a in [(1,0), (-1, 0), (0, 1), (0, -1)]]
    #     # skip nbs which were already seen, leave the room, or run into walls
    #     for nb in nbs:
    #         i,j = nb
    #         if nb in visited: continue
    #         if i < 0 or j < 0 or i >= m or j >= n: continue
    #         if room[i][j] == "#": continue
    #         visited.add(nb)
    #         queue.append((nb, steps + 1))
    # return -1

# transforms a recursive room into mundane rooms
# a recursive room has 5 entrances per side, the 5x5 mundane room too. We return a 20x20 distance matrix between each door
def rec2dist(rec):
    dist = np.zeros((20,20))
    room = rec.split("\n")
    m = len(room)
    n = len(room[0])
    for
    



# print(rec)

# print(mun)

# print(mun2matrix(mun["T"]))


def rec2

