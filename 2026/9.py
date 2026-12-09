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

while True:
    anyset = False
    for i in range(1, m-1):
        for j in range(1, n-1):
            if arr[i, j] != 0:
                continue

            # nbs = arr[i-1:i+2, j-1:j+2]
            t = arr[i-1, j]
            l = arr[i, j-1]
            b = arr[i+1, j]
            r = arr[i, j+1]

            if (t == 0 and b == 0 and l == 0) or (t == 0 and b == 0 and r == 0) or (l == 0 and r == 0 and b == 0) or (l == 0 and r == 0 and t == 0):
                # too many unknowns
                continue

            # check if top is unconnectable
            if t == 1 or t == 3 or t == 6 or t == 7:
                # check which other side is unconnectable
                if l == 1 or l == 2 or l == 5 or l == 7:
                    arr[i,j] = 4
                    anyset = True
                    continue
                elif b == 1 or b == 3 or b == 4 or b == 5:
                    arr[i,j] = 3
                    anyset = True
                    continue
                elif r == 1 or r == 2 or r == 4 or r == 6:
                    arr[i,j] = 5
                    anyset = True
                    continue

            # check if bottom is unconnectable
            elif b == 1 or b == 3 or b == 4 or b == 5:
                # check which other side is unconnectable
                if l == 1 or l == 2 or l == 5 or l == 7:
                    arr[i,j] = 6
                    anyset = True
                    continue
                elif r == 1 or r == 2 or r == 4 or r == 6:
                    arr[i,j] = 7
                    anyset = True
                    continue

            # left and right must both be unconnectable
            elif (l == 1 or l == 2 or l == 5 or l == 7) and (r == 1 or r == 2 or r == 4 or r == 6):
                arr[i,j] = 2
                anyset = True
                continue

            # check if top is connectable
            if t == 2 or t == 4 or t == 5:
                # check which other side is connectable
                if l == 3 or l == 4 or l == 6:
                    arr[i,j] = 7
                    anyset = True
                    continue
                elif b == 2 or b == 6 or b == 7:
                    arr[i,j] = 2
                    anyset = True
                    continue
                elif r == 3 or r == 5 or r == 7:
                    arr[i,j] = 6
                    anyset = True
                    continue

            # check if bottom is connectable
            elif b == 2 or b == 6 or b == 7:
                # check which other side is connectable
                if l == 3 or l == 4 or l == 6:
                    arr[i,j] = 5
                    anyset = True
                    continue
                elif r == 3 or r == 5 or r == 7:
                    arr[i,j] = 4
                    anyset = True
                    continue

            # left and right must both be connectable
            elif (l == 3 or l == 4 or l == 6) and (r == 3 or r == 5 or r == 7):
                arr[i,j] = 3
                anyset = True
                continue

    if not anyset: break



# now delete the border again:
arr = arr[1:-1, 1:-1]

print(arr)

total = 0
m, n = arr.shape

for i in range(m):
    for j in range(n):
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

        pos_factor = 1 + i + (j * 1000)
        total += base * pos_factor

print(total)
