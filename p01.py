from collections import Counter

input = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""".split("\n")

with open("p01.txt") as f:
    input = f.readlines()

values = [int(x) for x in input]

def prod_most_common(arr):
    c = Counter(arr)

    three = [x[0] for x in c.most_common(3)]
    return three[0] * three[1] * three[2]

def prod_least_common(arr):
    c = Counter(arr)

    lst = sorted([(v, k) for k, v in c.items()])

    return lst[0][1] * lst[1][1] * lst[2][1]

print(prod_most_common(values))
print(prod_least_common(values))

