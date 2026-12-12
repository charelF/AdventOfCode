input = open("12t").read()

rooms = input.split("\n\n\n")
rec = {}
mun = {}
for room in rooms:
    name, r, m = room.split("\n\n")
    name = name[6]
    rec[name] = r
    mun[name] = m


print(rec)

print(mun)


