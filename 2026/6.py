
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
while grid:
    remove = set()

    for light, conns in grid.items():
        if len(conns) < 3:
            remove.add(light)

    # print("remove ", remove)

    grid = {k: (v - remove) for (k,v) in grid.items() if k not in remove}

    print(grid)

