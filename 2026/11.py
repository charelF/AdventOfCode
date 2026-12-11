lines = open("11t").read().split("\n")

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
    # simple case: a = b + c
    if "if" not in line:
        # we have acc = prev + constant -> we revert: prev = acc - constant
        _, _, acc, _, constant, = line.split(" ")
        accsign = -1 if acc == "-acc" else 1
        c = int(constant)
        if accsign == 1:
            for low, high in ranges:
                yield (low - c, high - c)
        else:
            # if we actually had: acc = -prev + constant -> we revert to: -prev = acc - constant <=> prev = constant - acc
            # and that also requires flipping the range since the signs of a and b change
            for low, high in ranges:
                yield (c - high, c - low)

    # hard case: a = b + c if x






