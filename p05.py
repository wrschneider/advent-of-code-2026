def handle_button(cur_value: int, button: str) -> str:
    if len(button) == 3 and button[1].isdigit():
        if cur_value == "0": 
            return button[1]
        else:
            return cur_value + button[1]

    if button == "[bksp]":
        cur_value = cur_value[:-1]
        if len(cur_value) == 0: cur_value = "0"
        return cur_value

    if button == "[oct]":
        return oct(int(cur_value))[2:]
    
    if button.startswith("[*"):
        return str(int(cur_value) * int(button[2]))

    if button.startswith("[/"):
        return str(int(cur_value) // int(button[2]))

    if "->" in button:
        return cur_value.replace(button[1], button[4])
    
    raise Exception("should not be here")

# buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]".split(" ")

# real input
buttons = "[7] [*5] [1->9] [/3] [oct] [0->5] [9] [*9] [bksp]".split(" ")

reachable = set()
reachable.add("0")

print("*** part 1")

# BFS with fixed depth
for i in range(3):
    next_batch = set()
    # second pass
    for b in buttons:
        for r in reachable:
            result = handle_button(r, b)
            next_batch.add(result)

    reachable.update(next_batch)

x = sum([int(s) for s in reachable])
print(x)

print("*** part 2")

reachable = set()
reachable.add("0")
# iterate until we run out of new numbers to add
while True:
    next_batch = set()
    for b in buttons:
        for r in reachable:
            result = handle_button(r, b)
            if len(result) <= 4 and result not in reachable:
                next_batch.add(result)
    if next_batch:
        reachable.update(next_batch)
    else: 
        # nothing new to add
        break

x = sum([int(s) for s in reachable])
print(x)
