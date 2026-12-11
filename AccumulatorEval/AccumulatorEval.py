import copy
import re

file = open('input.txt')

acc = 2026
commands = []
for line in file:
    add_match = re.match("acc = acc \+ (-?\d+)( if acc ([<>]) (-?\d+))?", line.strip())
    if add_match is not None:
        if add_match.group(2) is not None:
            commands.append(('+', int(add_match.group(1)), (add_match.group(3), int(add_match.group(4)))))
        else:
            commands.append(('+', int(add_match.group(1)), None))

    sub_match = re.match("acc = (-?\d+) - acc( if acc ([<>]) (-?\d+))?", line.strip())
    if sub_match is not None:
        if sub_match.group(2) is not None:
            commands.append(('-', int(sub_match.group(1)), (sub_match.group(3), int(sub_match.group(4)))))
        else:
            commands.append(('-', int(sub_match.group(1)), None))

intervals = [(2026, 2026)]
for op, val, cond in reversed(commands):
    n_intervals = []
    for minv, maxv in intervals:
        if op == '+':
            con_minv = minv - val
            con_maxv = maxv - val
        else:
            con_minv = val - maxv
            con_maxv = val - minv

        if cond is not None:
            cop, cval = cond
            if cop == '>':
                n_minv = max(con_minv, cval + 1)
                n_maxv = con_maxv
            if cop == '<':
                n_minv = con_minv
                n_maxv = min(con_maxv, cval - 1)
        else:
            n_minv = con_minv
            n_maxv = con_maxv

        if n_minv <= n_maxv:
            n_intervals.append((n_minv, n_maxv))

        if cond is not None:
            cop, cval = cond
            if cop == '>':
                n_minv = minv
                n_maxv = min(cval, maxv)
            elif cop == '<':
                n_minv = max(cval, minv)
                n_maxv = maxv

            if n_minv <= n_maxv:
                n_intervals.append((n_minv, n_maxv))
    n_intervals.sort()
    merged = []
    for minv, maxv in n_intervals:
        if len(merged) == 0:
            merged.append([minv, maxv])
        else:
            l_minv, l_maxv = merged[-1]
            if minv <= l_maxv + 1:
                merged[-1][1] = max(l_maxv, maxv)
            else:
                merged.append([minv, maxv])
    intervals = copy.deepcopy(merged)

count = 0
for minv, maxv in intervals:
    count += maxv - minv + 1
print(count)