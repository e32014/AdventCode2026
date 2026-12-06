from sympy import false

file = open('input.txt')

graph = dict()
for line in file:
    start,ends = line.strip().split('-')
    for end in ends.split(','):
        if start not in graph:
            graph[start] = {end}
        else:
            graph[start].add(end)
        if end not in graph:
            graph[end] = {start}
        else:
            graph[end].add(start)

def untangle(top_left, start_left):
    poses = {top_left:(0,0)}
    queue = []
    queue += list(graph[top_left])

    while queue:
        next = queue.pop(0)
        if len(poses) == 1:
            if start_x:
                poses[next] = (1, 0)
            else:
                poses[next] = (0, 1)
        elif len(poses) == 2:
            if start_x:
                poses[next] = (0, 1)
            else:
                poses[next] = (1, 0)
        else:
            consider = []
            for neighbor in graph[next]:
                if neighbor in poses:
                    consider.append(poses[neighbor])
            if len(consider) == 1:
                x, y = consider[0]
                if x == 0:
                    poses[next] = (x, y + 1)
                else:
                    poses[next] = (x + 1, y)
            else:
                max_x = 0
                max_y = 0
                for x, y in consider:
                    max_x = max(max_x, x)
                    max_y = max(max_y, y)
                poses[next] = (max_x, max_y)
        for neighbor in graph[next]:
            if neighbor not in poses and neighbor not in queue:
                queue.append(neighbor)
    return poses


top_left = []
for key, val in graph.items():
    if len(val) == 2:
        top_left.append(key)


indexed_expected= list(enumerate([(47, 30), (29, 59), (56, 35)]))
expected_x = sorted(indexed_expected, key=lambda x:x[1][0])
expected_y = sorted(indexed_expected, key=lambda x:x[1][1])
desired = None
offset = None
for tl in top_left:
    for start_x in [True, False]:
        poses = untangle(tl, start_x)
        compare = list(enumerate([poses['1'], poses['2'], poses['3']]))
        comp_x = sorted(compare, key=lambda x: x[1][0])
        comp_y = sorted(compare, key=lambda x: x[1][1])
        if all([expected_ind == comp_ind for (expected_ind, _), (comp_ind, _) in zip(expected_x, comp_x)]) and \
            all([expected_ind == comp_ind for (expected_ind, _), (comp_ind, _) in zip(expected_y, comp_y)]):
            offset = (indexed_expected[0][1][0] - poses['1'][0], indexed_expected[0][1][1] - poses['1'][1])
            desired = poses
            break
    if desired is not None:
        break

off_x, off_y = offset
pos_x, pos_y = desired['2026']
print(pos_x + off_x, pos_y + off_y,sep=',')