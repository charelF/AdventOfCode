import re

input = open("7t").read()

def compute_is_from(a, c1, c2): 
    return (a[0] + c1, a[1] + c2)

def is_from(ref, c1, c2): 
    return lambda resolve: compute_is_from(resolve(ref), c1, c2)

def compute_is_between(a, b): 
    return ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)

def is_between(ref1, ref2): 
    return lambda resolve: compute_is_between(resolve(ref1), resolve(ref2))

IS_FROM_PATTERN = r" is ([+-]\d+),([+-]\d+) from (\w+)"
IS_AT_PATTERN = r" is at (-?\d+),(-?\d+)"
IS_BETWEEN_PATTERN = r" is between (\w+) and (\w+)"

def find(x):
    if match := re.search(rf"^{re.escape(x)}{IS_FROM_PATTERN}$", input, re.MULTILINE):
        a, b, c = match.groups()
        return is_from(c, int(a), int(b))
    if match := re.search(rf"^{re.escape(x)}{IS_AT_PATTERN}$", input, re.MULTILINE):
        a, b = match.groups()
        return (int(a), int(b))
    if match := re.search(rf"^{re.escape(x)}{IS_BETWEEN_PATTERN}$", input, re.MULTILINE):
        a, b, = match.groups()
        return is_between(a, b)

def solve(x):
    done = {}
    def resolve(x):
        print(done)
        if x not in done:
            value = find(x)
            done[x] = value(resolve) if callable(value) else value
        return done[x]
    return resolve(x)

print(solve("SHOVEL"))


