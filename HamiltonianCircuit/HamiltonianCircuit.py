import copy

file = open('input.txt')

open_left = { '.', '-', 'J', '7'}
open_up = { '.', '|', 'J', 'L'}
open_down = { '.', '|', 'F', '7'}
open_right = {'.', '-', 'F', 'L'}
costs = {'|': 2,
         '-': 3,
         'F': 5,
         '7': 7,
         'L': 11,
         'J': 13}

ds = {
    '|': [(0, -1), (0, 1)],
    '-': [(-1, 0), (1, 0)],
    'F': [(1, 0), (0, 1)],
    '7': [(-1, 0), (0, 1)],
    'L': [(1, 0), (0, -1)],
    'J': [(-1, 0), (0, -1)]
}
all_vals = open_left.union(open_up).union(open_down).union(open_right)

def stringify(grid):
    res = ""
    for line in grid:
        res += "".join(line)
        res +="\n"
    return res

def checkCycle(grid, x, y, sx, sy, ex, ey):
    cx = sx
    cy = sy
    prev = (x, y)
    while grid[cy][cx] != '.':
        print(grid[cy][cx], cx, cy, prev)
        for move_x, move_y in ds[grid[cy][cx]]:
            if (cx + move_x, cy + move_y) != prev:
                prev = (cx, cy)
                cx += move_x
                cy += move_y
                break

    return cx == ex and cy == ey


def consider(grid, x, y):
    max_y = len(grid)
    max_x = len(grid[0])
    valid = copy.deepcopy(all_vals)
    valid.remove('.')
    if x - 1 < 0 or grid[y][x-1] not in open_right:
        valid = valid.difference(open_left)
    if x + 1 >= max_x or grid[y][x+1] not in open_left:
        valid = valid.difference(open_right)
    if y - 1 < 0 or grid[y-1][x] not in open_down:
        print(x, y-1, grid[y-1][x])
        valid = valid.difference(open_up)
    if y + 1 >= max_y or grid[y+1][x] not in open_up:
        valid = valid.difference(open_down)
    if x - 1 >= 0 and grid[y][x-1] in open_right.difference({'.'}):
        valid = valid.intersection(open_left)
    if x + 1 < max_x and grid[y][x+1] in open_left.difference({'.'}):
        valid = valid.intersection(open_right)
    if y - 1 >= 0 and grid[y-1][x] in open_down.difference({'.'}):
        valid = valid.intersection(open_up)
    if y + 1 < max_y and grid[y+1][x] in open_up.difference({'.'}):
        valid = valid.intersection(open_down)
    if len(valid) == 1:
        return valid.pop()

    remainder = set()
    for rem in valid:
        (d1x, d1y), (d2x, d2y) = ds[rem]
        is_cycle = False
        if grid[y+d1y][x+d1x] != '.':
            is_cycle = checkCycle(grid, x, y, x+d1x, y+d1y, x+d2x, y+d2y)
        elif grid[y+d2y][x+d2x] != '.':
            is_cycle = checkCycle(grid, x, y, x+d2x, y+d2y, x+d1x, y+d1y)
        if not is_cycle:
            remainder.add(rem)
    if len(remainder) == 1:
        return remainder.pop()
    return '.'




curr = []
for line in file:
    curr.append(list(line.strip()))

change = True
while change:
    change = False
    next = copy.deepcopy(curr)
    for y in range(len(curr)):
        for x in range(len(curr[y])):
            if curr[y][x] == '.':
                conn = consider(curr, x, y)
                if conn != curr[y][x]:
                    next[y][x] = conn
                    change = True
    curr = next
total = 0
print(stringify(curr))
for y in range(len(curr)):
    for x in range(len(curr[y])):
        if curr[y][x] in {'.', '#'}:
            continue
        total += (1 + 1000 * x + y) * costs[curr[y][x]]

print(total)