import sympy as sp

with open("input.txt", "r") as f:
    lines = f.readlines()
    for i in range(len(lines)):
        lines[i] = lines[i].strip().split(" is ")

coordinate = {}
equations = []


def get_coordinate(a):
    if a not in coordinate:
        coordinate[a] = (sp.Symbol(a + "_x"), sp.Symbol(a + "_y"))

    return coordinate[a]


for a, b in lines:
    a_x, a_y = get_coordinate(a)

    if "at " in b:
        x, y = map(int, b.split("at ")[1].split(","))

        equations.append(a_x - x)
        equations.append(a_y - y)

    elif " from " in b:
        coor, j = b.split(" from ")
        dx, dy = map(int, coor.split(","))
        j_x, j_y = get_coordinate(j)

        equations.append(a_x - j_x - dx)
        equations.append(a_y - j_y - dy)

    elif "between" in b:
        j, k = b.split("between")[1].strip().split(" and ")

        j_x, j_y = get_coordinate(j)
        k_x, k_y = get_coordinate(k)

        equations.append(2 * a_x - j_x - k_x)
        equations.append(2 * a_y - j_y - k_y)


variables = []

for x, y in coordinate.values():
    variables.extend([x, y])

solution = sp.linsolve(equations, variables)


result = dict(zip(variables, next(iter(solution))))

x, y = coordinate["X"]
print(f"{result[x]},{result[y]}")
