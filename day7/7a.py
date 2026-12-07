with open("input.txt", "r") as f:
    lines = f.readlines()
    for i in range(len(lines)):
        lines[i] = lines[i].strip().split(" is ")

coordinate = {}
pending = []

for i in lines:
    a, b = i
    if "at " in b:
        coordinate[a] = tuple(map(int, b.split("at ")[1].split(",")))
    else:
        pending.append(i)

while pending and "SHOVEL" not in coordinate:
    i = pending.pop(0)
    a, b = i
    if " from " in b:
        coor, j = b.split(" from ")
        if j not in coordinate:
            pending.append(i)
        else:
            a_x, a_y = tuple(map(int, coor.split(",")))
            j_x, j_y = coordinate[j]
            coordinate[a] = (j_x + a_x, j_y + a_y)
    elif "between" in b:
        j, k = b.split("between")[1].strip().split(" and ")
        if j not in coordinate or k not in coordinate:
            pending.append(i)
        else:
            j_x, j_y = coordinate[j]
            k_x, k_y = coordinate[k]
            coordinate[a] = ((j_x + k_x) / 2, (j_y + k_y) / 2)

x, y = coordinate["SHOVEL"]
print(f"{int(x)},{int(y)}")
