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

## Part 2: first transitive closure over distances


while True:
    next_distances = dict()
    print(len(distances))
    for p1, d1 in distances.items():
        for p2, d2 in distances.items():
            # if know distances A->B and B->C then also know A->C
            if p1[1] == p2[0] and p1[0] != p2[1]:
                p3 = (p1[0], p2[1])
                if p3 in distances:
                    continue
                d3 = (d1[0] + d2[0], d1[1] + d2[1])
                next_distances[p3] = d3
                next_distances[(p3[1], p3[0])] = (-d3[0], -d3[1])


    #print(next_distances)
    if not next_distances:
        break
    distances.update(next_distances)

## substitute points that are known equal
substitutes = dict()
clean_distances = dict()
for p, d in distances.items():
    if d[0] == 0 and d[1] == 0 and p[0] < p[1]: substitutes[p[0]] = p[1]

for i in range(len(between)):
    for j in range(i+1, len(between)):
        (a1, (b1, c1)) = between[i]
        (a2, (b2, c2)) = between[j]

        if (b1 == b2 and c1 == c2) or (b1 == c2 and c1 == b2):
            if a2 < a1: (a1, a2) = (a2, a1)
            substitutes[a1] = a2

        elif a1 == a2:
            if b1 == b2: 
                if c2 < c1: (c1, c2) = (c2, c1)
                substitutes[c1] = c2

            elif c1 == c2:
                if b2 < b1: (b1, b2) = (b2, b1)
                substitutes[b1] = b2

            elif c1 == b2:
                if c2 < b1: (b1, c2) = (c2, b1)
                substitutes[b1] = c2
            
            elif b1 == c2:
                if b2 < c1: (c1, b2) = (b2, c1)
                substitutes[c1] = b2
        
    
for (p, d) in distances.items():
    if d[0] == 0 and d[1] == 0: continue
    key = substitutes.get(p, p)
    
    clean_distances[key] = d

clean_between = []
for bt in between:
    (a, (b,c)) = bt
    if a in substitutes: a = substitutes[a]
    if b in substitutes: b = substitutes[b]
    if c in substitutes: c = substitutes[c]

    clean_between.append((a, (b, c)))

between = clean_between
for bt in between:
    (a, (b,c)) = bt
    if (b,c) in distances or (a,b) in distances or (a,c) in distances:
        print("could determine more distances")


print(substitutes)
print("*** just looking at knowledge graph")

edges = defaultdict(set)

for p1, d1 in distances.items():
    (src, dest) = p1
    edges[src].add(dest)

for bt in between:
    a = bt[0]
    b = bt[1][0]
    c = bt[1][1]

    edges[a].add(b)
    edges[a].add(c)
    edges[b].add(a)
    edges[b].add(c)
    edges[c].add(a)
    edges[c].add(b)

reachable = {"X"}
next_reachable = {"X"}
while next_reachable:
    prev_reachable = next_reachable
    next_reachable = set()
    for n1 in prev_reachable:
        for n2 in edges[n1]:
            if n2 not in reachable:
                next_reachable.add(n2)
    reachable.update(next_reachable)

vars = list(reachable)
indexes = dict()
for i in range(len(vars)):
    indexes[vars[i]] = i

print("*** trying solver")
import numpy as np
a_rows = []
b_rows1 = []
b_rows2 = []
for k, v in known.items():
    if k not in reachable: continue
    
    # known constant
    a = [0]*len(vars)
    
    a[indexes[k]] = 1
    a_rows.append(a)
    b_rows1.append(v[0]) # can only solve for x/y one at a time
    b_rows2.append(v[1])

for p1, d1 in clean_distances.items():
    (src, dst) = p1
    if src not in reachable or dst not in reachable or (src in known and dst in known) or (src > dst):
        continue
    (dx, dy) = d1
    # src + d{x,y} = dst 
    # src - dst = dy
    a = [0] * len(vars)
    a[indexes[src]] = 1
    a[indexes[dst]] = -1
    a_rows.append(a)
    b_rows1.append(dx)
    b_rows2.append(dy)

for bt in set(clean_between):
    a = bt[0]
    b = bt[1][0]
    c = bt[1][1]
    
    if a not in reachable or b not in reachable or c not in reachable:
        continue

    #  a = (b+c)/2 => 2a = b + c => 2a - b - c = 0
    ar = [0] * len(vars)
    ar[indexes[a]] = 2
    ar[indexes[b]] = -1
    ar[indexes[c]] = -1
    if ar not in a_rows:
        a_rows.append(ar)
        b_rows1.append(0)
        b_rows2.append(0)


anp = np.array(a_rows)
np.savetxt("output.csv", anp, delimiter=",")
bnp1 = np.array(b_rows1, int)
bnp2 = np.array(b_rows2, int)

print(anp.shape)
print(bnp1.shape)

x1 = np.linalg.solve(anp, bnp1)
x2 = np.linalg.solve(anp, bnp2)

#print(x1)
#print(x2)

while True:
    # see if we can find anything new looking at known points and distances
    next_known = dict()

    for p, d in distances.items():
        (src, dst) = p

        if src in known and dst in known: continue
        else:
            (dx, dy) = d
            if src in known:
                next_known[dst] = (dx + known[src][0], dy + known[src][1])
            elif dst in known:
                next_known[src] = (known[dst][0] - dx, known[dst][1] - dy)

    # now go through betweens
    for bt in between:
        # a between b and c (2a - b - c = 0)
        a = bt[0]
        b = bt[1][0]
        c = bt[1][1]
        if a in known and b in known and c in known: continue
        # if only one unknown fill in 3rd
        if b in known and c in known:
            print("b and c known")
            # a halfway between b and c
            next_known[a] = (known[b][0] + known[c][0])//2, (known[b][1] + known[c][1])//2

        elif a in known and b in known:
            # a is halfway between b and (unknown c)
            print("a and b known")
            next_known[c] = 2*known[a][0] - known[b][0], 2*known[a][1] - known[b][1]
        elif a in known and c in known:
            print("a and c known")
            next_known[b] = 2*known[a][0] - known[c][0], 2*known[a][1] - known[c][1]
            
        elif a in known and (b,c) in distances:
            print("a distance known")
            d = distances[(b,c)]
            next_known[c] = (known[a][0] + d[0])//2, (known[a][1] + d[1])//2
            next_known[b] = (known[a][0] - d[0])//2, (known[a][1] - d[1])//2

        elif a in known or b in known or c in known:
            print(f"{a} {a in known}, {b} {b in known}, {c} {c in known}")
        elif b in known and (a,c) in distances:
            raise Exception("unhandled")
        elif c in known and (a,b) in distances:
            raise Exception("unhandled")
        
    if not next_known:
        break
    else: print(len(next_known))
    known.update(next_known)
 
print("** state known points")
for k,v in known.items():
    print(k, v)

print("** state outstanding distances w/at least 1 unknown")
for p,d in distances.items():
    if p[0] in known and p[1] in known: continue
    print(p, d)

print("** state outstanding betweens w/at least 1 unknown")
for bt in between:
    if bt[0] in known and bt[1][0] in known and bt[1][1] in known: continue
    print(bt)


print(known["X"])