import heapq
from collections import deque, defaultdict

file = open('input.txt')

neighbors = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def solve_one(grid, starts):
    queue = deque()
    dists = defaultdict(lambda: float('inf'))
    for start in starts:
        dists[start] = 0
        queue.append((start, 0))
    while queue:
        (x, y), dist = queue.popleft()
        for dx, dy in neighbors:
            if grid[y+dy][x+dx] != '#':
                new_pos = (x+dx, y+dy)
                if new_pos not in dists:
                    dists[new_pos] = dist + 1
                    queue.append((new_pos, dist + 1))
    return dists

def score(robots, dists):
    return max([dists[robot] for robot in robots])

def solve_two(grid, robots, dists, goals):
    best = {robots: 0}
    heap = [(score(robots, dists), 0, robots)]
    while heap:
        score_a, dist, curr = heapq.heappop(heap)
        if dist > best[curr]:
            continue
        if all([c_val in goals for c_val in curr]):
            return dist
        for dx, dy in neighbors:
            consider = []
            for x, y in curr:
                consider.append((x + dx, y + dy) if grid[y + dy][x + dx] != '#' else (x, y))
            if dist + 1 < best.get(tuple(consider), float('inf')):
                best[tuple(consider)] = dist + 1
                heapq.heappush(heap, (dist + 1 + score(consider, dists), dist + 1, tuple(consider)))
    return 0

robots = []
grid = []
goals = []
total = 1
for line in file:
    if line == '\n':
        dists = solve_one(grid, goals)
        total *= solve_two(grid, tuple(robots), dists, tuple(goals))
        robots = []
        grid = []
        goals = []
    else:
        for x, char in enumerate(line.strip()):
            if char == '@':
                robots.append((x, len(grid)))
            if char == 'S':
                goals.append((x, len(grid)))
        grid.append(line.strip())


dists = solve_one(grid, goals)
total *= solve_two(grid, tuple(robots), dists, tuple(goals))
print(total)