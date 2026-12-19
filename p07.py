import re
from collections import defaultdict

example = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B""".split("\n")

known = dict()
distances = dict()

line_dict = defaultdict(list)
between = []

with open("p07.txt") as f:
    lines = f.read().splitlines()
#lines = example

# one pass: pre-populate with known, start stack with shovel instruction, and build maps of instructions
stack = ["SHOVEL"]

for line in lines:
    match = re.search(r"(\w+) is at (\d+),(\d+)", line)
    if match:
        key = match.group(1)
        coords = (int(match.group(2)), int(match.group(3)))
        known[key] = coords
    
    else:
        m = re.search(r"(\w+) is ([+-][0-9]+),([+-][0-9]+) from (\w+)", line)
        if m:
            # src + delta = dest
            dst = key = m.group(1)
            line_dict[key].append(line)
            
            dx, dy = int(m.group(2)), int(m.group(3))
            src = m.group(4)
            distances[(src, dst)] = (dx, dy)
            distances[(dst, src)] = (-dx, -dy)

        m = re.search(r"(\w+) is between (\w+) and (\w+)", line)
        # X is between A and B => X = (A+B)/2
        if m:
            key = m.group(1)
            a = m.group(2)
            b = m.group(3)
            line_dict[key].append(line)
            between.append((key, (a,b)))

orig_known = known
# dfs until everything we need 
while stack:
    next_key = stack[-1]
    if next_key in known: 
        stack.pop()
        continue

    for line in line_dict[next_key]:
        # forward instructions
        match = re.search(r"(\w+) is between (\w+) and (\w+)", line)
        if match:
            key = match.group(1)
            src = match.group(2)
            dst = match.group(3)
            # do we know both coordinates?
            if src in known and dst in known:
                known[key] = (known[dst][0] + known[src][0]) // 2, (known[dst][1] + known[src][1]) // 2

            else:
                # put back on stack
                if src not in known and src not in stack: stack.append(src)
                if dst not in known and src not in stack: stack.append(dst)
            
        match = re.search(r"(\w+) is ([+-][0-9]+),([+-][0-9]+) from (\w+)", line)
        if match:
            key = match.group(1)
            src = match.group(4)
            dx, dy = int(match.group(2)), int(match.group(3))
            if src in known:
                known[key] = (dx + known[src][0], dy + known[src][1])
            else:
                if src not in stack: stack.append(src)

# come back to shovel
print(known["SHOVEL"])

## Part 2, just use a solver

import numpy as np
from numpy import linalg

known = orig_known

## but limit to vars reachable from X
target = "X"
reachable = set()
next_reachable = set(target)
while next_reachable:
    prev_reachable = next_reachable
    reachable.update(next_reachable)
    print(next_reachable)
    next_reachable = set()

    for p, d in distances.items():
        if p[0] in reachable and p[1] not in reachable: next_reachable.add(p[1])
        if p[1] in reachable and p[0] not in reachable: next_reachable.add(p[0])

    for bt in between:
        (a, (b,c)) = bt
        if a not in reachable and (b in reachable or c in reachable):
            next_reachable.add(a)
        if b not in reachable and (a in reachable or c in reachable):
            next_reachable.add(b)
        if c not in reachable and (a in reachable or b in reachable):
            next_reachable.add(c)

vars = [target] + list(x for x in reachable if x != target)
var_indexes = dict()
ct = len(vars)
for i in range(ct):
    var_indexes[vars[i]] = i

a_rows = []
bx = []
by = [] 
for k, v in known.items():
    if k not in reachable or k == target: continue
    row = [0]*ct
    row[var_indexes[k]] = 1
    bx.append(v[0])
    by.append(v[1])
    a_rows.append(row)

for p, d in distances.items():
    row = [0]*ct
    (src, dst) = p
    if src not in reachable and dst not in reachable: continue
    row[var_indexes[src]] = -1
    row[var_indexes[dst]] = 1
    a_rows.append(row)
    bx.append(d[0])
    by.append(d[1])

for bt in between:
    row = [0]*ct
    (a, (b,c)) = bt
    if a not in reachable and b not in reachable and c not in reachable: continue
    row[var_indexes[a]] = 2
    row[var_indexes[b]] = -1
    row[var_indexes[c]] = -1
    a_rows.append(row)
    bx.append(0)
    by.append(0)

# solve x coordinate
A = np.array(a_rows, dtype=int)
bx = np.array(bx, dtype=int)
by = np.array(by, dtype=int)

# underspecified system even after removing free vars so use lstsq instead
x, _, _, _ = linalg.lstsq(A, bx)
y, _, _, _ = linalg.lstsq(A, by)

print(f"{int(round(x[0]))},{int(round(y[0]))}")