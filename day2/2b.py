output = 0

with open("input.txt", "r") as f:
    lines = f.readlines()[0].strip()

check = "rvbgyo"
newLine = ""

for i in check:
    if lines.count(i) > 0:
        newLine += i * lines.count(i)

starting = "r"
string = "roygbv"

for i in range(len(newLine)):
    if newLine[i] == starting:
        output += len(string)
    else:
        if string.index(newLine[i]) > string.index(starting):
            output += string.index(newLine[i]) - string.index(starting)
        else:
            output += len(string) - string.index(starting) + string.index(newLine[i])
        starting = newLine[i]

print(output)
