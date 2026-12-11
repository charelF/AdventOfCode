lines = open("11").read().split("\n")

# part 1
acc = 2026
for line in lines: exec(line + " else acc" if "if" in line else line)
print(acc)

# part 2

# lets think how to invert
# x = y - 10 --> x + 10 = y --> y = x + 10
# x = 10 -> y = 20, x = 1 -> y = 11, x = 11, y = 21
# so: y = 20 -> x = 10. y = 10 -> x = 0: one y can be derived from one x

# with if:
# x = y - 10 if y > 10 else y
# y = 5 -> x = 5, 6 -> 6, 11 -> 1, 21 -> 11, ...
# so working backwards: x = 1 -> y = 1 or 11   |   x = 10 -> y = 10 or 20    \   x = 11 -> y = 21 
# y = 10 -> x = 10, y = 20 -> x = 10, y = 21 -> x = 11: one or two ys can be derived from one x
# so basically, for one set of results, there are two possible solutions (a range), for the other part, one possible
# y = (x + 10) if x > 10 else (x or x + 10)

# transforms [acc = 4769 - acc if acc < 2385] -> [acc = -acc + 4769 if acc < 2385]
def simplify(line):
    # transforms x - y into x + -y to only need to deal with additions
    line = line.replace(" - ", " + -").replace("--", "")
    # addition is commutative so we can reorder also the add to be always the first operand
    newacc, equals, a, plus, b, *rest = line.split(" ")
    if "acc" not in a: line = " ".join([newacc, equals, b, plus, a, *rest])
    return line

print([simplify(line) for line in lines])

def revert_exec(line, ranges):
    if "if" not in line:   # simple case: a = b + c
        # we have acc = prev + constant -> we revert: prev = acc - constant
        _, _, acc, _, constant, = line.split(" ")
        c = int(constant)
        sign = -1 if acc == "-acc" else 1
        for low, high in ranges:
            a, b = sign * (low - c), sign * (high - c)
            newlow, newhigh = min(a, b), max(a, b)
            # if accsign = -1, then the low and high are inverted, so its simplest to just "sort"/minmax the new range to guarantee order
            yield (newlow, newhigh)

    else:  # hard case: a = b + c if acc [<>] x
        _, _, acc, _, constant1, _, _, comp, constant2 = line.split(" ")
        c1, c2 = int(constant1), int(constant2)
        sign = -1 if acc == "-acc" else 1
        for low, high in ranges:
            # assuming the condition triggered
            a, b = sign * (low - c1), sign * (high - c1)
            newlow, newhigh = min(a, b), max(a, b)

            if comp == ">":
                newlow = max(newlow, c2 + 1)
            else:
                newhigh = min(newhigh, c2 - 1)

            if newlow <= newhigh: yield (newlow, newhigh)

            # assuming the condition did not trigger
            # then also we dont need to compute newlogh and newhigh because the condition did not trigger, instead we just did "else acc"
            if comp == ">":
                high = min(high, c2)
            else:
                low = max(low, c2)

            if low <= high: yield (low, high)

def merge(ranges):
    sorted_ranges = sorted(ranges, key=lambda r: r[0])
    if not sorted_ranges: return
    prevlow, prevhigh = sorted_ranges[0]
    for low, high in sorted_ranges:
        if low > prevhigh + 1:
            # we cant merge this, so we publish it now and reset
            yield prevlow, prevhigh
            prevlow, prevhigh = low, high
        else:
            # we can merge them
            prevhigh = max(high, prevhigh)
    # yield the remainder
    yield prevlow, prevhigh




simplified = [simplify(line) for line in lines]
rev = list(reversed(simplified))
ranges = ((2026, 2026),)
for line in rev: ranges = merge(revert_exec(line, ranges))
print(sum(high - low + 1 for low, high in ranges))







        







