file = open('input.txt')

pattern = 'roygbv'
curr = 'r'
dist = 0
counts = dict()

prog = file.readline().strip()
for chr in prog:
    if chr not in counts:
        counts[chr] = 1
    else:
        counts[chr] += 1

print(counts)
prev = None
while True:
    dist += len(pattern) * counts[curr]
    if prev is not None:
        dist -= 6
    prev = curr
    next = pattern[(pattern.index(curr) - 1 + len(pattern)) % len(pattern)]
    while next not in counts:
        next = pattern[(pattern.index(next) - 1 + len(pattern)) % len(pattern)]
    if next == 'r':
        break
    curr = next
    step =  pattern.index(curr) - pattern.index(prev)
    if step < 0:
        step += len(pattern)
    dist += step

print(dist)