file = open('input.txt')

seed = file.readline().split()[1]
start = int(file.readline().split()[2]) + 100000000000000
length= int(file.readline().split()[2])

def char_at(x):
    while x > len(seed):
        offset = x - len(seed)
        step = round((2 * offset) ** 0.5)
        x = step * (step + 3) // 2 - offset
    return seed[x-1]

print(''.join([char_at(x) for x in range(start, start + length)]))