from collections import Counter

# repeating pattern "roygbv"
pattern = "roygbv"

programs = [
    "roygbv",
    "vbgyor",
    "vvvvvv",
]

programs2 = [
    "vrvbvg",
    "groovyyoyo",
    "roygbvroygbvroygbv"
]

def distance(program):
    # we can look at this as incrementing a counter with modular arithmetic
    # for each instruction in program, advance to the next 

    moduli = [pattern.index(ch) for ch in program]
    cur_mod = 0
    dist = 0

    for m in moduli:
        diff = m - cur_mod
        if diff <= 0:
            diff += 6
        dist += diff
        cur_mod = m

    return dist

def max_distance(program):
    moduli = [pattern.index(ch) for ch in program]
    pctr = Counter(moduli)
    cur_mod = 0
    dist = 0

    while pctr:
        # the farthest is cur_mod, the next farthest is (cur_mod - 1) % 6 and so on
        for i in range(6):
            # print(pctr)
            next_mod = cur_mod - i
            if next_mod < 0: next_mod += 6
            if pctr[next_mod]:
                cur_mod = next_mod
                dist += (6 - i)
                pctr -= Counter([next_mod])
                # print(pattern[next_mod])
                break
    return dist


for p in programs:
    d = distance(p)
    print(d)

for p in programs2:
    print(max_distance(p))

with open("p02.txt") as f:
    p = f.readlines()[0]

print(distance(p))
print(max_distance(p))

