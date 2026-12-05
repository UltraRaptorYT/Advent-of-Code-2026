with open("input.txt", "r") as f:
    lines = f.readlines()
    for i in range(len(lines)):
        lines[i] = lines[i].strip()

maxLength = len(lines[0])
maxHeight = len(lines)

output = 0

for i in range(maxHeight):
    for j in range(maxLength):
        if lines[i][j] != "#":
            continue
        for k in range(1, min(maxHeight - i, maxLength - j)):
            if (
                lines[i + k][j] == "#"
                and lines[i][j + k] == "#"
                and lines[i + k][j + k] == "#"
            ):
                output += 1

print(output)
