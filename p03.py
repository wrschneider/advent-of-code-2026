def count_squares(map):
    # brute force suboptimal
    found = 0
    for i in range(len(map)):
        s = map[i]
        for j in range(len(s)):
            if s[j] != '#': continue

            # found tree
            for k in range(j + 1, len(s)):
                if s[k] != "#": continue

                diff = k - j
                if i + diff < len(map) and map[i + diff][j] == "#" and map[i + diff][k] == "#":
                    found += 1
        
    return found

def count_squares_with_rotation(map):
    found = 0
    # build set of coordinates

    coords = []
    for i in range(len(map)):
        s = map[i]
        for j in range(len(s)):
            if s[j] == '#': coords.append((i, j))
        
    coord_set = set(coords)

    # go through all pairs of coords and see if they define a square
    for i in range(0, len(coords)):
        for j in range(i + 1, len(coords)):
            r1, c1 = coords[i]
            r2, c2 = coords[j]
            if r2 < r1 or c2 <= c1: continue
            dr = r2 - r1
            dc = c2 - c1 
            # dr, dc both positive
            r3 = r1 + dc
            c3 = c1 - dr
            r4 = r3 + dr
            c4 = c3 + dc
            if (r3, c3) in coord_set and (r4, c4) in coord_set:
                found += 1

    return found  


examples_unparsed = [
"""#...#
.....
.....
.....
#...#""",

"""#...#
.....
..#.#
.....
#.#.#""",

"""#.#.#
.....
#.#.#
.....
#.#.#""",

"""#####
#####
#####
#####
#####""",
]

examples = [s.split("\n") for s in examples_unparsed]

examples2 = [s.split("\n") 
for s in [
""".#...
....#
.....
#....
...#.""",

"""#.###
.##.#
##.##
.#.#.
.##.#""",
"""#######
#######
#######
#######
#######
#######
#######""",
]
]

print("part 1 examples")
for s in examples:
    print(count_squares(s))

print("part 2 examples")
for s in examples2:
    print(count_squares_with_rotation(s))


with open("p03.txt") as f:
    map = f.readlines()

print("final")
print(count_squares(map))
print(count_squares_with_rotation(map))
