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

light = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

allDistance = {}

for side in list(light.keys()) + corner:
    pending = [side]
    distance = {side: 0}

    while len(pending) != 0:
        current = pending.pop(0)
        for i in connections[current]:
            if i not in distance:
                distance[i] = distance[current] + 1
                pending.append(i)

    allDistance[side] = distance


def calc_distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


x1, y1 = light["1"]
d1 = allDistance["1"]["2026"]
answer = []

for x in range(x1 - d1, x1 + d1 + 1):
    for y in range(y1 - d1, y1 + d1 + 1):
        point = (x, y)
        if (
            calc_distance(point, light["1"]) == d1
            and calc_distance(point, light["2"]) == allDistance["2"]["2026"]
            and calc_distance(point, light["3"]) == allDistance["3"]["2026"]
        ):
            answer.append(point)

dx = light["2"][0] - light["1"][0]
dy = light["2"][1] - light["1"][1]

for side in corner:
    difference = allDistance[side]["2"] - allDistance[side]["1"]

    if difference == dx + dy:
        bottomLeft = side
        break

# Calculate the distance difference from the corner
difference = allDistance[bottomLeft]["2026"] - allDistance[bottomLeft]["1"]

# Filter the six possible answers
for x, y in answer:
    dx = x - light["1"][0]
    dy = y - light["1"][1]

    if dx + dy == difference:
        print(f"{x},{y}")
