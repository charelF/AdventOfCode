lines = open("11").read().split("\n")
acc = 2026
for line in lines: exec(line + " else acc" if "if" in line else line)
print(acc)
