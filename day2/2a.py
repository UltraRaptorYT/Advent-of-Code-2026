output = 0

with open("input.txt", "r") as f:
    lines = f.readlines()[0].strip()

string = "roygbv"
starting = "r"

for i in range(len(lines)):
    if lines[i] == starting:
        output += len(string)
    else:
        if string.index(lines[i]) > string.index(starting):
            output += string.index(lines[i]) - string.index(starting)
        else:
            output += len(string) - string.index(starting) + string.index(lines[i])
        starting = lines[i]

print(output)
