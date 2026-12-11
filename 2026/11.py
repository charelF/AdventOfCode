lines = open("11").read().split("\n")
acc = 2026
for line in lines: exec(line + " else acc" if "if" in line else line)
print(acc)

# one liner baby!!
[exec(line + " else acc" if "if" in line else line) for line in ["acc = 2026"] + open("11").read().split("\n") + ["print(acc)"]]

# part 2

lines = open("11").read().split("\n")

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

# working through the sample
# acc = acc + 48 if acc < 460
# acc = 1538 - acc
# acc = 2109 - acc if acc > 1055
# acc = acc + 513
# acc = acc + -8 if acc > 1554
# acc = 3937 - acc
# acc = 4773 - acc if acc > 2385
# acc = acc + 1 if acc > 2380
# acc = 4765 - acc if acc < 2382
# acc = acc + -1 if acc < 2384
# acc = 4769 - acc if acc < 2385
# acc = acc + -359

# transforms [acc = 4769 - acc if acc < 2385] -> [acc = -acc + 4769 if acc < 2385]
def simplify(line):
    # transforms x - y into x + -y to only need to deal with additions
    line = line.replace(" - ", " + -").replace("--", "")
    # addition is commutative so we can reorder also the add to be always the first operand
    newacc, equals, a, plus, b, *rest = line.split(" ")
    if "acc" not in a: line = " ".join([newacc, equals, b, plus, a, *rest])
    return line

lines = [simplify(line) for line in lines]

# def revert(line, ranges):
#     if "if" not in line:
#         new_acc, 
