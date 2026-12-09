import math
input = """Seed: abcde
Password start: 60
Password length: 8""".split("\n")

input2 = """Seed: nrjgmfpv
Password start: 1492
Password length: 16""".split("\n")

input = input2

seed = input[0].split(": ")[1]
start = int(input[1].split(": ")[1])
ln = int(input[2].split(": ")[1])

start = start + 100000000000000

pwd = seed
last_seed = 0
i = 0
last_size = len(seed)

ranges = []

# crude combination of brute force and solving sum(1...N) = N*(N-1)/2 for N
# observe that at any given ith turn the last i chars are appended from index i, seen earlier in the string
# we can trace the small subset of strings backward to an earlier place it is appended within a single turn
reverse_flag = 1
find_start = start - 1
find_end = start + ln

while True:
    i = int(math.sqrt(2 * (find_end - len(seed))))

    last_size = len(seed) + ((i+1)*i)//2

    dest_start = last_size
    dest_end = last_size + i
    src_start = i + 1
    src_end = i + i + 2

    print(f"dest: {dest_start}..{dest_end}, from src: {src_start}..{src_end}")

    if find_start >= dest_start and find_end <= dest_end:
        # take offset
        offset = find_start - dest_start
        print(offset)
        # and reverse
        find_end = src_end - offset - 1
        find_start = find_end - ln
        reverse_flag = reverse_flag * -1
    else: 
        break
    

print(find_start, find_end)
i = 0
# now brute force to get this far
while len(pwd) <= find_end:
    suffix = pwd[i:i+i+1][::-1]
    # print(i, len(pwd), pwd, suffix)
    pwd = pwd + suffix
    i = i + 1
    # print(len(pwd))

#print(find_start, find_end)
result = pwd[find_start:find_end][::reverse_flag]
print(len(result))
print(result)