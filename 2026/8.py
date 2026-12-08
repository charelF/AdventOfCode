from functools import cache


# Seed: abcde
# Password start: 60
# Password length: 8

# Seed: cthspkfg
# Password start: 1402
# Password length: 16

seed = "abcde"
start = 60
length = 8

# seed = "cthspkfg"
# start = 1402
# length = 16

n = 0
while len(seed) <= start + length:
    n += 1
    print()
    print(n)
    new = seed[n-1:n+n-1][::-1]
    print(seed + " + " + new)
    seed += new
    print(len(seed))

s1 = seed[start-1:start+length-1]
print(s1)
print(s1[::-1])

# dceacbed


# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd + ceacbedeacc
#                                                    ^^^^^^^^

# we add something to the back of the string
# but 



# part 2
# each step, the seed grows by n

# seed = "abcde"
# start = 100000000000060
# length = 8

# seed = "abcde"
# start = 60
# length = 8

seed = "cthspkfg"
start = 1402 + 100000000000000
length = 16


# simulates growing the seed and returns which iteration n produces a seed of size seedlen that includes the index idx

@cache
def simulate(seedlen, idx):
    n = 0
    while seedlen < idx:
        n += 1
        seedlen += n
    return n, seedlen

def traceback(positions, base_seed):
    for pos in positions:
        # to handle the end condition
        if pos <= len(base_seed):
            yield pos
            continue

        # else, simulate how long the seed needs to be to find n
        # simulate seed growing to find which iteration n creates index pos in the seed
        # returns the n and also the length of the seed then
        n, seedlen = simulate(len(base_seed), pos)

        # find length of seed just before that (before we added n to it)
        prevlen = seedlen - n

        # offset of the position in the new n
        offset = pos - prevlen

        # the sequence of size n that was added in iteration n is taken from previous seed pos n, its the sequence seed[n:n+n]
        # we subtract offset to take care of the reversing
        yield n + n - offset

# determine the positions we need to find
positions = list(range(start, start+length))

while True:
    print(list(positions))
    newpos = list(traceback(positions, seed))
    if newpos == positions:
        break
    else:
        positions = newpos

print(positions)
print("part2: ", "".join(seed[i-1] for i in positions))


# beautiful!
# [100000000001402, 100000000001403, 100000000001404, 100000000001405, 100000000001406, 100000000001407, 100000000001408, 100000000001409, 100000000001410, 100000000001411, 100000000001412, 100000000001413, 100000000001414, 100000000001415, 100000000001416, 100000000001417]
# [26533058, 26533057, 26533056, 26533055, 26533054, 26533053, 26533052, 26533051, 26533050, 26533049, 26533048, 26533047, 26533046, 26533045, 26533044, 26533043]
# [13490, 13491, 13492, 13493, 13494, 13495, 13496, 13497, 13498, 13499, 13500, 13501, 13502, 13503, 13504, 13505]
# [212, 211, 210, 209, 208, 207, 206, 205, 204, 203, 202, 201, 200, 199, 198, 197]
# [26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 19, 20]
# [9, 8, 7, 6, 13, 12, 11, 10, 9, 8, 7, 15, 14, 13, 9, 8]
# [1, 8, 7, 6, 4, 5, 2, 3, 1, 8, 7, 7, 3, 4, 1, 8]
# [1, 8, 7, 6, 4, 5, 2, 3, 1, 8, 7, 7, 3, 4, 1, 8]

