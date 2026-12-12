example = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""

UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)
DIRECTIONS = [UP, DOWN, LEFT, RIGHT]

def parse_region(region):
    lines = region.split("\n")
    robots = []
    obstructions = set()
    shelters = set()
    
    for i in range(len(lines)):
        ln = lines[i]
        for j in range(len(ln)):
            if ln[j] == "@": robots.append((i, j))
            elif ln[j] == "#": obstructions.add((i, j))
            elif ln[j] == "S": shelters.add((i, j))

    return(robots, obstructions, shelters)

def dfs(r, obstructions, shelters):
    stack = [(r, 0)]
    cache = dict() # pos -> best distance so far

    while stack:
        (pos, turns) = stack.pop()

        if pos in cache and cache[pos] <= turns:
            continue
        
        cache[pos] = turns

        if pos in shelters:
            continue # no more moves

        for d in DIRECTIONS:
            next_pos = pos[0] + d[0], pos[1] + d[1]
            if next_pos in obstructions:
                continue

            stack.append((next_pos, turns + 1))
    
    for s in shelters:
        if s in cache:
            return cache[s]

def process_region(region):
    state_dict = dict() # memoized dict of state(robot1, robot2, robot3) -> total moves

    (robots, obstructions, shelters) = region
    
    total = 0
    for r in robots:
        # for part 1 there is a barrier between robots such that we can treat each independently 
        turns = dfs(r, obstructions, shelters)
        print(turns)
        total += turns
    return total

s = example
with open("p10.txt") as f:
    s = f.read()

regions = s.split("\n\n")

total_turns = 1
for region_text in regions:
    region = parse_region(region_text)
    turns = process_region(region)
    total_turns *= turns

print(total_turns)
