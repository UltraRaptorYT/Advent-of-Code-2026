with open("input.txt", "r") as f:
    op = f.read().strip().split(" ")

for i in op:
    op[op.index(i)] = i.replace("[", "").replace("]", "")


unique = []


def getValue(value, op):
    if op == "oct":
        value = int(oct(value).replace("0o", ""))
    elif op == "bksp":
        value = value // 10
    elif "*" in op:
        value *= int(op.split("*")[1])
    elif "/" in op:
        value //= int(op.split("/")[1])
    elif "->" in op:
        a, b = op.split("->")
        value = int(str(value).replace(a, b))
    else:
        value = int(str(value) + str(op))
    return value


for i in op:
    for j in op:
        for k in op:
            result = getValue(getValue(getValue(0, i), j), k)
            if result not in unique:
                unique.append(result)
print(sum(unique))
