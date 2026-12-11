lines = open("11").readlines()
acc = 2026
for line in lines:
    exec(line.strip() + " else acc" if "if" in line else line.strip())
print(acc)
