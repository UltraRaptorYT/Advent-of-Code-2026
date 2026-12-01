from collections import Counter

with open("input.txt", "r") as f:
    lines = f.readlines()
    for i in range(len(lines)):
        lines[i] = lines[i].strip()
    counts = Counter(lines)

output = 1
sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)[-3:]
for i in range(3):
    output *= int(sorted_counts[i][0])
print(output)
