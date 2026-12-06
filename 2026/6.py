
##################################################################
lines = open("6").readlines()

lines = [line.strip() for line in lines]
print(lines)

# parsing
grid = {}
for line in lines:
    light, conns = line.split("-")
    conns = set(conns.split(","))
    print(light, conns)
    grid[light] = grid.get(light, set()) | conns
    for conn in conns:
        grid[conn] = grid.get(conn, set()) | {light}

print("grid ", grid)

# working inwards
# part 1
# while grid:
#     remove = set()

#     for light, conns in grid.items():
#         if len(conns) < 3:
#             remove.add(light)

#     grid = {k: (v - remove) for (k,v) in grid.items() if k not in remove}

#     print(grid)






print(grid)

print(len(grid))

import numpy as np
print(np.sqrt(len(grid)))

# arr = np.zeros((n, n))

for light, conns in grid.items():
    if len(conns) == 2:
        print(light, conns)

import networkx as nx

G = nx.from_dict_of_lists(grid)


# for node in G.nodes:
#     neighbors = list(G.neighbors(node))
#     print(node, neighbors)

##################################################################
n = 41


template = nx.grid_2d_graph(n, n)

print("here1")
matcher = nx.isomorphism.GraphMatcher(template, G)
print("here2")
# if not matcher.is_isomorphic():
#     raise ValueError("G is not a n × n grid")

print("here3")
# GraphMatcher maps template coordinates -> nodes in G
coord_to_node = next(matcher.isomorphisms_iter())

# {(row, column): actual_node}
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
    # print(id1a, id2a, id3a)

    diff1 = (id1a - id1).tolist()
    diff2 = (id2a - id2).tolist()
    diff3 = (id3a - id3).tolist()

    # print(diff1, diff2, diff3)

    if diff1 == diff2 and diff2 == diff3:
        break

print("found")
print(i, diff1)

print(varr)
print(np.argwhere(varr == 2026))




# arr = np.pad(arr, 60, mode="constant", constant_values=-1)


# for i in arr:
#     for j in arr[0]:


# 462', '1195', '1353'}}
# 1681
# 41.0
# 715 {'955', '527'}
# 361 {'1613', '1463'}
# 1654 {'1645', '1023'}
# 279 {'234', '1580'}
# here1
# here2
# here3
# found
# 4 [[-20, -26]]
# [[1654 1023   69 ...  413  234  279]
#  [1645  719   92 ...  239 1175 1580]
#  [ 407  677  308 ... 1033  877  471]
#  ...
#  [1627  676  456 ... 1668  165 1330]
#  [1463 1583 1172 ... 1124  511  527]
#  [ 361 1613  387 ...  

# [[13 12]]


ida2026 = [13 12]
diff = [[-20, -26]]

[-20, -26] = ([13 12] - id1)

== 33,38