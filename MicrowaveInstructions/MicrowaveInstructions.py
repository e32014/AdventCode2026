import re
from functools import lru_cache

file = open('input.txt')

instructs = file.readline().strip().split(' ')
def processing_inst(value, inst):
    append = re.match('\[(\d+)]', inst)
    if append is not None:
        return int(str(value) + append.group(1))
    mult = re.match('\[\*(\d+)]', inst)
    if mult is not None:
        return value * int(mult.group(1))
    div = re.match('\[/(\d+)]', inst)
    if div is not None:
        return value // int(div.group(1))
    rep = re.match('\[(\d+)->(\d+)]', inst)
    if rep is not None:
        return int(str(value).replace(rep.group(1), rep.group(2)))
    octo = re.match('\[oct]', inst)
    if octo is not None:
        return int("{:o}".format(value))
    bksp = re.match('\[bksp]', inst)
    if bksp is not None:
        return value // 10
    return value

visited = set()
queue = [0]
while len(queue) > 0:
    curr = queue.pop()
    if curr in visited:
        continue
    visited.add(curr)
    for inst in instructs:
        next = processing_inst(curr, inst)
        if next <= 9999:
            queue.append(next)


print(sum(visited))