
##################################################################
lines = open("6").readlines()

lines = [line.strip() for line in lines]

# parsing
grid = {}
for line in lines:
    light, conns = line.split("-")
    conns = set(conns.split(","))
    grid[light] = grid.get(light, set()) | conns
    for conn in conns:
        grid[conn] = grid.get(conn, set()) | {light}


# working inwards
# part 1

import copy
before = copy.deepcopy(grid)

while grid:
    remove = set()
    for light, conns in grid.items():
        if len(conns) < 3:
            remove.add(light)
    grid = {k: (v - remove) for (k,v) in grid.items() if k not in remove}
    if not grid:
        print("part 1 ", remove)

# resetting for part 2
grid = before

import numpy as np
import networkx as nx

n = int(np.sqrt(len(grid)))



G = nx.from_dict_of_lists(grid)

template = nx.grid_2d_graph(n, n)

matcher = nx.isomorphism.GraphMatcher(template, G)
# GraphMatcher maps template coordinates -> nodes in G
coord_to_node = next(matcher.isomorphisms_iter())

arr = np.zeros((n, n), dtype=int)
for coordinate, node in coord_to_node.items():
    arr[coordinate] = int(node)

variations = [
    arr
    ,np.flipud(arr)
    ,np.fliplr(arr)

    ,np.rot90(arr, k=1)
    ,np.rot90(np.flipud(arr), k=1)
    ,np.rot90(np.fliplr(arr), k=1)

    ,np.rot90(arr, k=1)
    ,    np.rot90(np.flipud(arr), k=2)
    ,    np.rot90(np.fliplr(arr), k=2)

    ,np.rot90(arr, k=3)
    ,    np.rot90(np.flipud(arr), k=3)
    ,    np.rot90(np.fliplr(arr), k=3)
]

##################################################################
id1 = np.array([47,30], dtype=int)
id2 = np.array([29,59], dtype=int)
id3 = np.array([56,35], dtype=int)

# id1 = np.array([11, 20], dtype=int)
# id2 = np.array([10, 22], dtype=int)
# id3 = np.array([12,20], dtype=int)


for (i, varr) in enumerate(variations):
    id1a = np.argwhere(varr == 1)
    id2a = np.argwhere(varr == 2)
    id3a = np.argwhere(varr == 3)

    diff1 = (id1a - id1).tolist()
    diff2 = (id2a - id2).tolist()
    diff3 = (id3a - id3).tolist()

    if diff1 == diff2 and diff2 == diff3:
        break

ida2026 = np.argwhere(varr == 2026)
print("part 2", ida2026 - diff1)