with open("input.txt", "r") as f:
    line = "".join(f.read().split("\n")).strip()

output = 0
for j in range(1, len(line) + 1):
    check = True
    counter = {}
    for k in range(len(line)):
        char = line[k]
        if k % j not in counter:
            counter[k % j] = []
        if char not in counter[k % j] and char != "?":
            counter[k % j].append(char)
        if len(counter[k % j]) > 1:
            check = False
            break
    if check:
        output += j
        break
print(output)
