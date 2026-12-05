with open("input.txt", "r") as f:
    lines = f.readlines()
    for i in range(len(lines)):
        lines[i] = lines[i].strip()

output = 0
for i in lines:
    for j in range(1, len(i) + 1):
        check = True
        counter = {}
        for k in range(len(i)):
            char = i[k]
            if k%j not in counter:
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
