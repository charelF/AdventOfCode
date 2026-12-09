import numpy as np
import sys

# functions

def get_possibilities(i, j):
    if arr[i, j] != 0: return

    t = arr[i-1, j]
    l = arr[i, j-1]
    b = arr[i+1, j]
    r = arr[i, j+1]

    top_allows_connection = t == 0 or t in (2, 4, 5)
    top_allows_no_connection = t == 0 or t in (1, 3, 6, 7)

    left_allows_connection = l == 0 or l in (3, 4, 6)
    left_allows_no_connection = l == 0 or l in (1, 2, 5, 7)

    bottom_allows_connection = b == 0 or b in (2, 6, 7)
    bottom_allows_no_connection = b == 0 or b in (1, 3, 4, 5)

    right_allows_connection = r == 0 or r in (3, 5, 7)
    right_allows_no_connection = r == 0 or r in (1, 2, 4, 6)

    if (
        top_allows_connection
        and bottom_allows_connection
        and left_allows_no_connection
        and right_allows_no_connection
    ): yield 2

    if (
        left_allows_connection
        and right_allows_connection
        and top_allows_no_connection
        and bottom_allows_no_connection
    ): yield 3

    if (
        bottom_allows_connection
        and right_allows_connection
        and top_allows_no_connection
        and left_allows_no_connection
    ): yield 4

    if (
        bottom_allows_connection
        and left_allows_connection
        and top_allows_no_connection
        and right_allows_no_connection
    ): yield 5

    if (
        top_allows_connection
        and right_allows_connection
        and bottom_allows_no_connection
        and left_allows_no_connection
    ): yield 6

    if (
        top_allows_connection
        and left_allows_connection
        and bottom_allows_no_connection
        and right_allows_no_connection
    ): yield 7


def get_cost():
    for i in range(1, m-1):
        for j in range(1, n-1):
            if arr[i,j] == 2:
                base = 2
            elif arr[i,j] == 3:
                base = 3
            elif arr[i,j] == 4:
                base = 5
            elif arr[i,j] == 5:
                base = 7
            elif arr[i,j] == 6:
                base = 11
            elif arr[i,j] == 7:
                base = 13
            else:
                continue

            pos_factor = 1 + (i-1) + ((j-1) * 1000)
            yield base * pos_factor

# TODO: this could be optimised to not just give the next tile, but instead sort the tiles by 
# number of possibilities that they allow, we try those first that allow least of them
def next_coord(i,j):
    if j < n-2:
        return i,(j+1)
    else:
        if i < m-2:
            return (i+1),1
    return None, None

def solve(i, j):
    if np.all(arr != 0): 
        # solved
        return True

    if arr[i,j] != 0:
        return solve(*next_coord(i,j))

    for candidate in get_possibilities(i,j):
        arr[i,j] = candidate

        # only the last tile allows to close the loop
        if is_in_closed_loop(i,j) and np.any(arr == 0):
            # this candidate closes a loop, and is not the last tile. we reset it, and continue with next one
            arr[i,j] = 0
            continue

        if solve(*next_coord(i,j)):
            return True

        # no solution found
        arr[i,j] = 0
    return False

# returns neighbours of arr[i,j]
def get_neighbours(i,j):
    if arr[i,j] == 1 or arr[i,j] == 0:
        return
    elif arr[i,j] == 2:
        yield (i-1, j)
        yield (i+1, j)
    elif arr[i,j] == 3:
        yield (i, j-1)
        yield (i, j+1)
    elif arr[i,j] == 4:
        yield (i+1, j)
        yield (i, j+1)
    elif arr[i,j] == 5:
        yield (i+1, j)
        yield (i, j-1)
    elif arr[i,j] == 6:
        yield (i-1, j)
        yield (i, j+1)
    elif arr[i,j] == 7:
        yield (i-1, j)
        yield (i, j-1)


# follows path starting at i,j. returns True if arr[i,j] is part of a closed loop, otherwise returns False
def is_in_closed_loop(i,j):
    if arr[i,j] == 1 or arr[i,j] == 0:
        return False

    curr = (i,j)
    known = set()
    while True:
        known.add(curr)
        nbs = set(get_neighbours(*curr))

        # if any neighbour is a end # or unknown . we are not in a loop
        if any(arr[nb] == 0 or arr[nb] == 1 for nb in nbs):
            return False

        # see if there are any unknown neighbours
        nbs -= known

        # if no unknown neighbours, we are in a loop
        if not nbs:
            return True

        # else, we check the next neighbour, which is just any neighbour. pop works fine, as we throw away this nbs in the next iteration anyway
        curr = nbs.pop()


# code

lines = open("9").readlines()
arr = np.zeros((len(lines), len(lines[0])-1))
for i, line in enumerate(lines):
    for j, c in enumerate(line.strip()):
        if c == "#": arr[i,j] = 1
        if c == "|": arr[i,j] = 2
        if c == "-": arr[i,j] = 3
        if c == "F": arr[i,j] = 4
        if c == "7": arr[i,j] = 5
        if c == "L": arr[i,j] = 6
        if c == "J": arr[i,j] = 7

arr = np.pad(arr, 1, constant_values=1)
m, n = arr.shape

sys.setrecursionlimit(m * n + 100)

while True:
    anyset = False
    for i in range(1, m-1):
        for j in range(1, n-1):
            possibilities = list(get_possibilities(i, j))
            if len(possibilities) == 1:
                arr[i,j] = possibilities[0]
                anyset = True

    if not anyset: break

print("p1 ", sum(get_cost()))

# backtrack for part 2
# same problem as sudoku: there is a single solution, we need to find it. try things along the way, backtrack if not possible
# we can start with the output of part .

solve(1, 1)
print("p2 ", sum(get_cost()))





