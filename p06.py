from collections import defaultdict

example = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""".split("\n")

def parse_graph(lines):
    d = defaultdict(set)
    for ln in lines:
        src, lst_str = ln.split("-")
        lst = lst_str.split(",")
        for dst in lst:
            d[src].add(dst)
            d[dst].add(src)

    return d


with open("p06.txt") as f:
    lines = f.read().splitlines()

d = parse_graph(lines)

# corners have degree 2, edges have degree 3
corners = [k for k,v in d.items() if len(v) == 2]
edges = [k for k,v in d.items() if len(v) == 3]

def bfs(corner, graph):
    depths = []
    prev_round = {corner}
    depths = [{corner}]
    visited = {corner}

    while True:
        next_round = set()
        for v in prev_round:
            for e in graph[v]:
                if e not in visited:
                    next_round.add(e)
                    visited.add(e)

        if not next_round:
            break
        
        depths.append(next_round)
        prev_round = next_round
    return depths

# center is shared on long diagonals
lds = []
for c in corners:
    results = bfs(c, d)
    l = len(results)
    long_diagonal = results[l // 2]
    lds.append(long_diagonal)

result = lds[0]
for ld in lds:
    result = result.intersection(ld)

print(result)

print("*** part 2")

# lay out graph in any orientation to start
# start with top border, starting from a corner
grid = []
visited = {corners[0]}
row = [corners[0]]

# bootstrap with one adjacent piece
e = next(e for e in d[corners[0]])
row.append(e)
visited.add(e)

# top is border
while row[-1] not in corners:
    c = next(x for x in d[row[-1]] if (x in edges or x in corners) and x not in visited)
    row.append(c)
    visited.add(c)

grid.append(row)

# we know it's a square and we know how long it is, fill the rest in
for i in range(len(row) - 1):
    next_row = []
    # fill in remainder
    # first must be an edge piece directly under row[0]
    for i in range(len(row)):
        candidates = d[row[i]]
        e = next(c for c in candidates if c not in visited)
        next_row.append(e)
        visited.add(e)
    
    row = next_row
    grid.append(next_row)

points = dict()
for i in range(len(grid)):
    row = grid[i]
    for j in range(len(row)):
        if grid[i][j] in {"1", "2", "3", "2026"}:
            points[grid[i][j]] = (i, j)
    
for k, v in points.items():
    print(f"1 to {k}: {v[0] - points["1"][0]}, {v[1] - points["1"][1]}")

"""
doing the last mile by hand:

# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.

# from 1 to 2 delta must be 18, -29
# from 1 to 3 delta must be -9, -5

## results looked like
1 to 2: -29, -18. (y, -x)
1 to 2026: -22, -17 
1 to 3: -5, 9 (y, -x)
1 to 1: 0, 0

# similar transform yields -17, 22 from origin
# so if origin is 47,30 then 2026 is 30,52
### 
"""