import math

file = open("input.txt")

points = []
for y, row in enumerate(file):
    for x, val in enumerate(row):
        if val == '#':
            points.append((x, y))

s_points = set(points)
found = set()
for pos, (x1, y1) in enumerate(points):
    for i in range(pos + 1, len(points)):
        (x2, y2) = points[i]
        rise = y2 - y1
        run = x2 - x1
        if run <= 0:
            if (x1 + rise, y1 - run) not in s_points:
                continue
            if (x2 + rise, y2 - run) not in s_points:
                continue
            found.add(((x1, y1), (x1 + rise, y1 - run), (x2, y2), (x2 + rise, y2 - run) ))

print(len(found))