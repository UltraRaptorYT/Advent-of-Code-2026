with open("input.txt", "r") as f:
    op = f.read().strip().split(" ")

for i in op:
    op[op.index(i)] = i.replace("[", "").replace("]", "")


unique = [0]
pending = [0]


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


while len(pending) > 0:
    current = pending.pop(0)
    for i in op:
        result = getValue(current, i)
        if result > 9999:
            continue
        if result not in unique:
            unique.append(result)
            pending.append(result)

print(sum(unique))
