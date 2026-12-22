# NGL I didn't solve part 2 fully.
# algorithm worked but slow and didn't scale to handle exploding space with # of robots in of second region 
# was able to establish lower and upper bounds and guess, knowing the values for all the other regions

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
DIRECTIONS = [LEFT, UP, DOWN, RIGHT] # greedy - down and right will be tried first b/c top of stack

def parse_region(region):
    lines = region.split("\n")
    robots = []
    obstructions = set()
    shelters = []
    
    for i in range(len(lines)):
        ln = lines[i]
        for j in range(len(ln)):
            if ln[j] == "@": robots.append((i, j))
            elif ln[j] == "#": obstructions.add((i, j))
            elif ln[j] == "S": shelters.append((i, j))

    return(robots, obstructions, shelters)

def dfs(r, obstructions, shelters):
    stack = [(r, 0, [])]
    cache = dict() # pos -> best distance so far
    turns_cache = dict() # turns taken to get that distance

    while stack:
        (pos, turns, turns_list) = stack.pop()

        if pos in cache and cache[pos] <= turns:
            continue
        
        cache[pos] = turns
        turns_cache[pos] = turns_list

        if pos in shelters:
            continue # no more moves

        for d in DIRECTIONS:
            next_pos = pos[0] + d[0], pos[1] + d[1]
            if next_pos in obstructions:
                continue

            stack.append((next_pos, turns + 1, turns_list + [d]))
    
    for s in shelters:
        if s in cache:
            return (cache[s], turns_cache[s])

# part 2
def dfs_broadcast(robots, obstructions, shelters, longest_path, longest_path_len):
    # state is pos of all 3 robots collectively
    stack = [(robots, 0)]
    cache = dict() # pos -> best distance so far
    iterations = 0
    shelters = tuple(shelters)

    best = longest_path_len
    
    while stack:
        (robots, turns) = stack.pop()
        
        key = tuple(robots)

        if key in cache and cache[key] <= turns:
            continue
        
        cache[key] = turns

        if key == shelters:
            print("found first final state", turns)
            best = turns
            to_remove = set()
            for k, v in cache.items():
                if v > best: to_remove.add(k)
            for k in to_remove: del cache[k]

            continue # no more moves
        
        iterations += 1
        if iterations % 10000000 == 0: print("iterations" , iterations, "best so far", best)
        if best is not None and turns + 1 >= best: continue
        
        # greedy - explore longest single path first
        if iterations - 1 < len(longest_path):
            dirs = [d for d in DIRECTIONS if d != longest_path[iterations-1]]
            dirs.append(longest_path[iterations-1])
        else:
            dirs = DIRECTIONS

        for d in dirs:
            next_state = []
            moved_count = 0
            for r in robots:
                next_pos = r[0] + d[0], r[1] + d[1]
                if next_pos in obstructions:
                    next_pos = r
                else:
                    moved_count += 1
                next_state.append(next_pos)

            if moved_count > 0:
                key = tuple(next_state)
                if key in cache and cache[key] <= turns:
                    continue

                # at least one can move
                stack.append((next_state, turns + 1))
                
        
    print("part 2 region", best)
    return best

def process_region(region):
    state_dict = dict() # memoized dict of state(robot1, robot2, robot3) -> total moves

    (robots, obstructions, shelters) = region
    
    turns_list = []

    for r in robots:
        # for part 1 there is a barrier between robots such that we can treat each independently 
        turns_and_path = dfs(r, obstructions, shelters)
        turns_list.append(turns_and_path)
    return turns_list

def process_region_broadcast(region, max_turns_list, limit):
    (robots, obstructions, shelters) = region
    
    turns = dfs_broadcast(robots, obstructions, shelters, max_turns_list, limit)
    print(turns)
    return turns

with open("p10.txt") as f:
    s = f.read()
# s = example

regions = s.split("\n\n")

# test theory that broadcast should be less than moving all individually
total_turns = 1
total_turns_broadcast = 1
region_num = 0
for region_text in regions:
    region_num += 1
    # if region_num != 2: continue
    print(f"processing region {region_num}")
    region = parse_region(region_text)
    turns_list = process_region(region)
    # find longest path for individual robot to pre-seed
    turns = sum(x[0] for x in turns_list)
    total_turns *= turns
    #print(turns_list)
    for r in turns_list:
        path_str = ""
        for d in r[1]:
            ch = ""
            if d == LEFT: ch = "L"
            elif d == RIGHT: ch = "R"
            elif d == UP: ch = "U"
            elif d == DOWN: ch = "D"
            else: print("unknown",d)
            path_str = path_str + ch
        print("path", path_str)

    longest_path = max(turns_list, key=lambda elt: elt[0])[1]
    longest_path_len = max(turns_list, key=lambda elt: elt[0])[0]

    turns_broadcast = process_region_broadcast(region, longest_path, longest_path_len*2)
    
    total_turns_broadcast *= turns_broadcast

print("part 1", total_turns)
print("part 2", total_turns_broadcast)

"""
path RRRRDDLLDDRRDDRR
path DDDDRRDDRRRR
path RRRRRRDDDDDD
path DDRRUURRDDDDRRDD 16 + 12 + 12 + 16 => 29 somehow?
"""