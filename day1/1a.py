from collections import Counter

with open("input.txt", "r") as f:
    lines = f.readlines()
    for i in range(len(lines)):
        lines[i] = lines[i].strip()
    counts = Counter(lines)

output = 1
for i in range(3):
    output *= int(counts.most_common(3)[i][0])
print(output)
