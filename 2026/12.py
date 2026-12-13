input = open("12").read()
from collections import deque
import heapq
import numpy as np
from functools import cache
import matplotlib.pyplot as plt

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
    return np.inf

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


def solve_rec_room_dijkstra(room, start, end, child_distances=None):
    # in this case, the state is a door
    # a door is represented by the owning block coords (i,j) and side where it sits on this block (side)
    # so the state is (i, j), door = state
    if start == end: return 0

    m = len(room)
    n = len(room[0])
    # steps dont have the same weight, so we use dijkstra, which uses a priority queue
    # also the state is more complicated, now we also need to remember which side we entered from each node
    queue = []
    heapq.heappush(queue, (0, start))
    # with dijkstra, there may multiple paths to a node, and we want the shortest one
    # we know that the priority queue always returns the currently cheapest route
    # so once we pop a route to state X, then only we should mark it as visited
    # in BFS, we mark the route to X as visited on insertion
    # but in dijkstra it would be wrong, because this could prevent re-visiting a shorter route to this state
    # its possible to rewrite dijkstra to insert on discovery, but then we need to also insert the cost, so we can overwrite if we find a cheaper route
    visited = set()
    while queue:
        steps, state = heapq.heappop(queue)
        # so we can skip here, because we already discovered a shorter route to this state
        if state in visited: continue
        visited.add(state)
        if state == end: return steps
        (i, j), side = state
        room_name = room[i][j]
        if child_distances is None:
            room_distances = mun2matrix(M[room_name])
        else:
            room_distances = child_distances[room_name]

        # for each state, we have 4 neighbours:
        # the 3 (other) doors of the room we are in, and the 1 door of the room that may be connected to this door
        
        # first, we simulate the 3 other doors in this room
        for other_side in {N, E, S, W} - {side}:
            nb_state = ((i, j), other_side)
            cost = room_distances[side, other_side]
            if cost == np.inf: continue  # no route possible
            if nb_state not in visited:
                heapq.heappush(queue, (steps + cost, nb_state))

        # the 4th neighbour is the door of the neighbouring block that is next to this door, exactly 1 step away
        # we find it by using the door side (N, E, S, W) to infer which side we step. E.g. if we are east door, we step to i+0, j+1
        di, dj = [(-1, 0), (0, 1), (1, 0), (0, -1)][side]  #
        ni, nj = i + di, j + dj
        # then the neighbours state is that block, but opposite site since we enter there
        nb_state = ((ni, nj), opposite[side])
        if 0 <= ni < m and 0 <= nj < n and nb_state not in visited:
            heapq.heappush(queue, (steps + 1, nb_state))

    return np.inf

# transforms a recursive room into mundane rooms
# a recursive room has 5 (D) entrances per side, the 5x5 mundane room too. We return a 20x20 (4Dx4D) distance matrix between each door
def rec2matrix(rec):
    room = rec.split("\n")
    m = len(room)
    n = len(room[0])
    # the complicated room can be enter from any outside entrance, and the once on the corners even from two sides
    doors = [((0, j), N) for j in range(n)]
    doors += [((i, n - 1), E) for i in range(m)]
    doors += [((m - 1, j), S) for j in reversed(range(n))]
    doors += [((i, 0), W) for i in reversed(range(m))]

    # the distance matrix we compute for each door
    # each door is both an entrance and an exit
    dist = np.zeros((len(doors), len(doors)))
    for i, entrance in enumerate(doors):
        for j, exit in enumerate(doors):
            dist[i,j] = solve_rec_room_dijkstra(room, entrance, exit)
    return dist
    

print(mun2matrix(M["T"]))
print(rec2matrix(R["T"]))

# so now we have solved this: we can find here the shortest path between any door and any other door for this 5x5 example

# 92tt9
# 2929t
# TTt2T
# ttt29
# 99t9t

# next, we need to solve it here: 

# 9222992299t9tt9t9tt992229
# ttt9t222t29t2tt9t2ttttt9t
# t2ttt222t2t9t9tt9t9tt2ttt
# t9t299t222tt22ttt22tt9t29
# 9tt9t292299tt299tt299tt9t
# 92299922299229992229t9tt9
# 222t2ttt9t222t2ttt9t9t2tt
# 222t2t2ttt222t2t2tttt9t9t
# 9t222t9t299t222t9t29tt22t
# 292299tt9t292299tt9t9tt29
#
# 92tt9 92tt9 t9tt992299 92tt9
# 2929t 2929t 9t2tt222t2 2929t
# TTt2T TTt2T t9t9t222t2 TTt2T
# ttt29 ttt29 tt22t9t222 ttt29
# 99t9t 99t9t 9tt2929229 99t9t
#
# t9tt9t9tt9t9tt99229992229
# 9t2tt9t2tt9t2tt222t2ttt9t
# t9t9tt9t9tt9t9t222t2t2ttt
# tt22ttt22ttt22t9t222t9t29
# 9tt299tt299tt29292299tt9t
# 9222992229t9tt992229t9tt9
# ttt9tttt9t9t2ttttt9t9t2tt
# t2tttt2tttt9t9tt2tttt9t9t
# t9t29t9t29tt22tt9t29tt22t
# 9tt9t9tt9t9tt299tt9t9tt29

# The final large matrix is made up of multiple tousands of instances of the same building blocks
# And for each building block, we know know what are the possible ways through it, and for each, how much they cost

# actually, there is a simplification:
# only the middle doors seem to be lead to paths, even for recursive rooms

# RD = {}
# for (k,v) in R.items():
#     RD[k] = rec2matrix(v)
#     print(RD[k])
#     plt.matshow(RD[k])
#     ax = plt.gca()
#     side_length = len(v.splitlines())
#     middle = [i * side_length + side_length // 2 for i in range(4)]
#     labels = [f"{side}-center ({index})" for side, index in zip("NESW", middle)]
#     ax.set_xticks(middle, labels)
#     ax.set_yticks(middle, labels)
#     ax.set_title(f"Room {k}")
# plt.show()

# this allows to simplify rec2matrix from before. in some ways it becomes similar now to mun 2 matrix
def rec2matrix_simplified(rec, child_distances=None):
    room = rec.split("\n")
    m = len(room)
    n = len(room[0])
    # we know we only need the doors in the middle
    # so the distance matrix is simple N E S W again
    doors = [((0, n//2), N), ((m//2, n-1), E),
             ((m-1, n//2), S), ((m//2, 0), W)]
    dist = np.zeros((4, 4))
    for i, entrance in enumerate(doors):
        for j, exit in enumerate(doors):
            dist[i,j] = solve_rec_room_dijkstra(room, entrance, exit, child_distances)
    return dist

# honestly i dont like this fucking puzzle, if you would know this stupid shit that only middle doors exist
# then i could have just taken a simpler appraoch form the beginning! fuck puzzles like this

# finally we can solve
# first, we create the mundante 4x4 distance matrix (since we know only 1 door (the middle door) per side opens)
mundane = {name: mun2matrix(room) for name, room in M.items()}

# then we can compute the recursive distance matrix: here its the stupid implied knowledge of the puzzle that tells us
# that only 4 doors are open, again one per side, the others are closed
# this means, we can create a 4x4 distance matrix using rec2matrix_simplified
# for the general case, we would need to compute a 4 x (num doors per side) distance matrix
recursive = {name: rec2matrix_simplified(room, mundane) for name, room in R.items()}

# repeat this shit: since no matter how many recursions, it always stays just the middle doors
after_1 = {name: rec2matrix_simplified(room, recursive) for name, room in R.items()}
after_2 = {name: rec2matrix_simplified(room, after_1) for name, room in R.items()}
after_3 = {name: rec2matrix_simplified(room, after_2) for name, room in R.items()}
after_4 = {name: rec2matrix_simplified(room, after_3) for name, room in R.items()}
after_5 = {name: rec2matrix_simplified(room, after_4) for name, room in R.items()}
after_6 = {name: rec2matrix_simplified(room, after_5) for name, room in R.items()}
after_7 = {name: rec2matrix_simplified(room, after_6) for name, room in R.items()}
after_8 = {name: rec2matrix_simplified(room, after_7) for name, room in R.items()}

# finally, 8 recursions applied to door T, we compute the path from west to east
print(int(after_8["T"][W, E]))


