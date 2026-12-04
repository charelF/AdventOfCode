from itertools import permutations, product, cycle, islice

lines = open("4").readlines()
print(lines)

def find_candidates(subset: set[str], n: int):
    for i in range(0, n):
        options = list(product(subset, repeat=i+1))
        for o in options:
            yield("".join(o), "".join(islice(cycle(o), n)))

    # initial_options = list(permutations(subset))
    # initial_options = list(product(subset))

    # first we return all the permutations: abc, acb, bca, ..
    # for p in initial_options:
    #     yield("".join(p), "".join(islice(cycle(p), n)))

    # # then we start adding repetitions towards the end: abca, abcc, cbaa, ..., abcaa, ...
    # for i in range(0, n - len(subset)):
    #     addition_options = list(product(subset, repeat=i+1))
    #     for io in initial_options:
    #         for ao in addition_options:
    #             c = io + ao
    #             yield("".join(c), "".join(islice(cycle(c), n)))


# print(list(find_candidates({"a", "b", "c"}, 4)))
# exit()

total = 0
for l in lines:
    line = l.strip()
    unique = {c for c in line.replace("?", "")}
    print(f"line: {line}")

    # to skip lines with only ??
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


print(total)

# 7721 too low