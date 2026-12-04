file = open('input.txt')

total = 0
code=''.join(file.readlines()).replace('\n','')

for size in range(1, len(code)+1):
    possible = [{'r', 'o', 'y', 'g', 'b', 'v'} for _ in range(size)]
    for i in range(0, len(code), size):
        sub = code[i:i+size]
        for j, car in enumerate(sub):
            if car != '?':
                possible[j] = possible[j].intersection({car})
        if not all(possible):
            break
    if all(possible):
        total += len(possible)
        break

print(total)