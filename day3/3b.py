with open("input.txt", "r") as f:
    lines = f.readlines()
    for i in range(len(lines)):
        lines[i] = lines[i].strip()

maxLength = len(lines[0])
maxHeight = len(lines)

treePositions = []
output = 0

for i in range(maxHeight):
    for j in range(maxLength):
        if lines[i][j] == "#":
            treePositions.append((i, j))


def distance(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


for w in range(len(treePositions)):
    for x in range(len(treePositions)):
        i1, j1 = treePositions[w]
        i2, j2 = treePositions[x]

        di = i2 - i1
        dj = j2 - j1

        if di <= 0 or dj < 0:
            continue

        c = (i2 - dj, j2 + di)
        d = (i1 - dj, j1 + di)

        if c in treePositions and d in treePositions:
            output += 1


print(output)
