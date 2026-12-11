example = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""

instructions = example.split("\n")

def handle_one_instruction(acc, instr):
    if "acc > " in instr:
        limit = int(instr.split(">")[1])
        if acc <= limit: return acc
    elif "acc < " in instr:
        limit = int(instr.split("<")[1])
        if acc >= limit: return acc

    tokens = instr.split(" ")
    operator = tokens[3]
    operand1 = tokens[2]
    operand2 = tokens[4]
    if operand1 == "acc": 
        operand1 = acc
    else: 
        operand1 = int(operand1)
    if operand2 == "acc": 
        operand2 = acc
    else:
        operand2 = int(operand2)
    if operator== "+":
        return operand1 + operand2
    else:
        return operand1 - operand2

with open("p11.txt") as f:
    parsed = f.read().splitlines()
    instructions = parsed

print("*** part 1")
acc = 2026
for i in instructions:
    acc = handle_one_instruction(acc, i)
    
print(acc)

print("*** part 2")

def search_ranges(ranges, instr):
    # ranges: list of tuples(low, high) inclusive on both ends
    
    # if there's no condition: for the low/high points of interval there is only one way to get it.
    #  acc = acc + lit => next_desired = desired - lit 
    #  acc = acc - lit => next desired = desired + lit
    #  acc = lit - acc => next desired = lit - desired

    # if there IS a condition then there can be two resulting ranges:
    #  1) no-op pass-through - for portion of original range that DOES NOT meet condition
    #  2) same transform to low/high, for portions of RESULTING VALUE that DOES meet condition
    next_ranges = []

    tokens = instr.split(" ")
    operator = tokens[3]
    operand1 = tokens[2]
    operand2 = tokens[4]
    
    for r in ranges:
        (low, high) = r

        if operand1 == "acc" and operator == "+":
            candidate_low = low - int(operand2)
            candidate_high = high - int(operand2)

        elif operand1 == "acc" and operator == "-":
            candidate_low = low + int(operand2)
            candidate_high = high + int(operand2)

        elif operand2 == "acc" and operator == "-":
            candidate_low = int(operand1) - low
            candidate_high = int(operand1) - high

        if candidate_low > candidate_high:    
            (next_low, next_high) = (candidate_high, candidate_low)
        else:
            (next_low, next_high)= (candidate_low, candidate_high)

        # figure out portion of range in limit, portion of range out of limit
        within_range = None
        outside_range = None
        if "acc > " in instr:
            limit = int(tokens[-1])
            # at least some is within range
    
            if next_high > limit: # at least part is in range
                within_range = (max(next_low, limit + 1), next_high)
            if low <= limit: # at least part is outside range
                outside_range = (low, min(high, limit))

        elif "acc < " in instr:
            limit = int(tokens[-1])
            if next_low < limit: # at least part is in range
                within_range = (next_low, min(next_high, limit - 1))
            if high >= limit: # at least part is outside range
                outside_range = (max(low, limit), high)

        else:
            within_range = (next_low, next_high)

        if within_range: next_ranges.append(within_range)
        if outside_range and outside_range[1] >= outside_range[0]:
            next_ranges.append(outside_range)
    
    # consolidate ranges
    next_ranges.sort()
    final_ranges = [next_ranges[0]]
    for next_range in next_ranges[1:]:
        
        if next_range[0] <= final_ranges[-1][1] + 1:
            final_ranges[-1] = (final_ranges[-1][0], next_range[1])
        else:
            final_ranges.append(next_range)
    return final_ranges

ctr = 0
ranges = [(2026, 2026)]
for instr in instructions[::-1]:
    ranges = search_ranges(ranges, instr)
    print(ctr, len(instructions), len(ranges))
    # print("; ".join(str(i) for i in desired))
    
    ctr += 1
    
ctr = 0
for r in ranges:
    ctr += r[1]-r[0]+1

print(ctr)
"""
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382 
acc = acc + -1 if acc < 2384 #2385 
acc = 4769 - acc if acc < 2385 # 2385 => 2384 OR 2385
acc = acc + -359 # prev = 2385
"""
