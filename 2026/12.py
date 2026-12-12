input = open("12t").read()
from collections import deque
import heapq
import numpy as np
from functools import cache

rooms = input.split("\n\n\n")
R = {}
M = {}
for room in rooms:
    name, r, m = room.split("\n\n")
    name = name[6]
    R[name] = r
    M[name] = m

N, E, S, W = range(4)
opposite = {
    N: S,
    E: W,
    S: N,
    W: E
}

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
@cache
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


def solve_rec_room_dijkstra(room, start, end):
    # start and end are state tuple, first el = coord, second el = where from
    if start == end: return 0
    if start[0] == end[0]:
        # same door, but differt entrances: this same construction is lower down redone and explaine in more detail
        return mun2matrix(M[room[start[0], start[0]]])[start[1], end[1]]

    m = len(room)
    n = len(room[0])
    # steps dont have the same weight, so we use dijkstra, which uses a priority queue
    # also the state is more complicated, now we also need to remember which side we entered from each node
    queue = []
    heapq.heappush(queue, (0, start))
    visited = {start}
    while queue:
        (enter_side_current, coords), steps = heapq.heappop(queue)
        if coords == end: return steps
        nbs = [(coords[0] + a[0], coords[1] + a[1]) for a in [(-1,0), (0, 1), (1, 0), (0, -1)]]
        # skip nbs which were already seen, leave the room, or run into walls
        for (i, j), exit_side_current in zip(nbs, [N, E, S, W]):
            enter_side_neighbour = opposite[exit_side_current]
            nb_state = ((i, j), enter_side_neighbour)
            if nb_state in visited: continue
            if i < 0 or j < 0 or i >= m or j >= n: continue
            visited.add(nb_state)
            # main novelty: the step function now uses the mundane representations distance matrix
            room_name = room[i,j]
            mun_dist_matrix = mun2matrix(M[room_name])
            cost = mun_dist_matrix[enter_side_current, exit_side_current]
            queue.append((nb_state, steps + cost))

    return -1

# transforms a recursive room into mundane rooms
# a recursive room has 5 entrances per side, the 5x5 mundane room too. We return a 20x20 distance matrix between each door
def rec2matrix(rec):
    dist = np.zeros((20,20))
    room = rec.split("\n")
    m = len(room)
    n = len(room[0])
    # each side can be entered with 5 doors, so 20 doors total
    entrances = [
        ((0, 0), W),
        ((0, 0), N),
        ((0, 1), N),
        ((0, 2), N),
        ((0, 3), N),
        ((0, 4), N),
        ((0, 4), E),
        ((1, 4), E),
        ((2, 4), E),
        ((3, 4), E),
        ((4, 4), E),
        ((4, 4), S),
        ((4, 3), S),
        ((4, 2), S),
        ((4, 1), S),
        ((4, 0), S),
        ((4, 0), W),
        ((3, 0), W),
        ((2, 0), W),
        ((1, 0), W),
    ]
    exits = [(door, opposite[side]) for door, side in entrances]
    for i, entrance in enumerate(entrances):
        for j, exit in enumerate(exits):
            dist[i,j] = solve_rec_room_dijkstra(room, entrance, exit)
    return dist
    




print(mun2matrix(M["T"]))
print(rec2matrix(R["T"]))
