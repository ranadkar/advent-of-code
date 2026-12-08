with open("in.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()]

seed = list(lines[0].split()[-1])
start = int(lines[1].split()[-1]) - 1
length = int(lines[2].split()[-1])


gen = seed

n = 1
while len(gen) < start + length:
    suffix = gen[n - 1 : 2 * n - 1]
    gen.extend(reversed(suffix))
    n += 1

password = gen[start : start + length]
print("".join(password))
