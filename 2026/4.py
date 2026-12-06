from itertools import permutations, product, cycle, islice

lines = open("4").readlines()
print(lines)

def find_candidates(subset: set[str], n: int):
    for i in range(0, n):
        options = list(product(subset, repeat=i+1))
        for o in options:
            yield("".join(o), "".join(islice(cycle(o), n)))

total = 0
for l in lines:
    line = l.strip()
    unique = {c for c in line.replace("?", "")}
    print(f"line: {line}")

    # to skip lines with only question marks
    if not unique:
        total += 1
        continue

    for candidate, full_pattern in find_candidates(unique, len(line)):
        match = True
        for real, cand in zip(line, full_pattern):
            if real == "?": continue
            if real == cand: continue
            match = False
            break

        if match:
            print("instr", len(candidate))
            total += len(candidate)
            break


print("part1 ", total)

code = "".join([l.strip() for l in lines])
print(code)

# lets build it iteratively

# def match(c1, c2):
#     for l1, l2 in zip(c1, c2):
#         if l1 == l2 or l1 == "?" or l2 == "?":
#             continue
#         return False
#     return True

# def match(target, pattern):
#     p = len(pattern)
#     for i, l in enumerate(target):
#         if l == "?": continue
#         if l == pattern[i % p]: continue
#         return False
#     return True

print(code)

for p in range(1, len(code) + 1):
    good = True
    for i in range(p):
        pattern_set = set(code[i::p]) - {"?"}
        if len(pattern_set) <= 1:
            continue
        else:
            good = False
            break
    if good:
        print(p)
    
    
print("e")
    
    
    
    # good = True  # life is good
    
    
    
    # wfor i, _ in enumerate(code):
    #     if code[i%p]
    #     if code[i] == "?": continue
    #     if code[i] == code[i % p] or code[i % p] == "?":
    #         continue
    #     else:
    #         good = False
    # if good:
    #     print(p)
    #     break
    
    

    # print("p ", p)
    # for i in range(0, p):
    #     print(code[i:p:p])
    # for i in range(0, )

    # print(p)
    # print(code[0::p])



