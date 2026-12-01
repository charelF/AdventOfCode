open("1").readlines()

import pandas as pd
print(pd.read_csv("1t"))

lines = open("1").readlines()
m = {}
for line in lines:
    ln = line.strip()
    m[ln] = m.get(ln, 0) + 1

n = sorted(m.items(), key=lambda x: x[1], reverse=True  )

print(n)

print(215 * 637 * 983)

print(893 * 991 * 249)