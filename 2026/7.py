import re

input = open("7").read()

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

# part 2
# actually its just equations
# coordinate = complex number

from sympy import Eq, I, Symbol, linsolve

IS_FROM = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")
IS_AT = re.compile(r"(\w+) is at (-?\d+),(-?\d+)")
IS_BETWEEN = re.compile(r"(\w+) is between (\w+) and (\w+)")

equations = []

symbols = {}
def symbol(name):
    if name not in symbols:
        symbols[name] = Symbol(name)
    return symbols[name]

for line in input.split("\n"):
    if match := IS_FROM.fullmatch(line):
        name, x, y, ref = match.groups()
        equations.append(Eq(symbol(name), symbol(ref) + int(x) + I * int(y)))
    if match := IS_AT.fullmatch(line):
        name, x, y = match.groups()
        equations.append(Eq(symbol(name), int(x) + I * int(y)))
    if match := IS_BETWEEN.fullmatch(line):
        name, ref1, ref2 = match.groups()
        equations.append(Eq(2 * symbol(name), symbol(ref1) + symbol(ref2)))

unknowns = tuple(symbols.values())
print(unknowns)
(solution,) = linsolve(equations, unknowns)  # there is just one solution

print(solution[unknowns.index(symbol("X"))])