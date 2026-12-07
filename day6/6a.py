with open("input.txt", "r") as f:
    lines = f.readlines()
    for i in range(len(lines)):
        lines[i] = lines[i].strip().split("-")

connections = {}


def add_connection(a, b):
    if a in connections:
        connections[a].append(b)
    else:
        connections[a] = [b]


for a, b in lines:
    for i in b.split(","):
        add_connection(a, i)
        add_connection(i, a)

corner = []
for i, k in connections.items():
    if len(k) == 2:
        corner.append(i)

allDistance = {}

for side in corner:
    pending = [side]
    distance = {side: 0}

    while len(pending) != 0:
        current = pending.pop(0)
        for i in connections[current]:
            if i not in distance:
                distance[i] = distance[current] + 1
                pending.append(i)

    allDistance[side] = distance

maxDistance = list(next(iter(allDistance.values())).values())[-1]

middle = 0

middleDistance = []

for i in corner:
    middleDistance.append([k for k, v in allDistance[i].items() if v == maxDistance / 2])

for i in middleDistance[0]:
    if all(i in j for j in middleDistance):
        middle = i

print(middle)
