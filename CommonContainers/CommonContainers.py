from functools import reduce

file = open('input.txt')

counts = dict()

for line in file:
    val = int(line.strip())
    if val not in counts:
        counts[val] = 1
    else:
        counts[val] += 1

print(reduce(lambda result, val: result * val, [key for key, _ in sorted(counts.items(), key= lambda item: item[1], reverse=False)][:3], 1))