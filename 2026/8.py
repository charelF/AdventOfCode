# Seed: abcde
# Password start: 60
# Password length: 8

# Seed: cthspkfg
# Password start: 1402
# Password length: 16

seed = "abcde"
start = 60000
length = 8

# seed = "cthspkfg"
# start = 1402
# length = 16

n = 0
while len(seed) <= start + length:
    n += 1
    seed += seed[n-1:n+n-1][::-1]
    print()
    print(seed)

print(seed[start-1:start+length-1])

