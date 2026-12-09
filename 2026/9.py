import numpy as np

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

def get_possibilities(arr, i, j):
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



while True:
    anyset = False
    for i in range(1, m-1):
        for j in range(1, n-1):
            possibilities = list(get_possibilities(arr, i, j))
            if len(possibilities) == 1:
                arr[i,j] = possibilities[0]
                anyset = True

    if not anyset: break

total = 0
m, n = arr.shape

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
        total += base * pos_factor

print("p1 ", total)

# backtrack for part 2
# same problem as sudoku: there is a single solution, we need to find it. try things along the way, backtrack if not possible
# we can start with the output of part .







