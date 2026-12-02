

with open("in.txt", "r") as f:
    steps = f.read().strip()


# steps = "rybryb"

colors = "roygbv"
dists = {c: i for i, c in enumerate(colors)}


counts = {}
for step in steps:
    counts[step] = counts.get(step, 0) + 1


order = "rvbgyo"

steps = ""

for c in order:
    steps += c * counts.get(c, 0)
    

cur = "r"
total = 0
for step in steps:
    if dists[step] <= dists[cur]:
        # print("jump")
        total += len(colors)

    total += dists[step] - dists[cur]
    
    # print(cur, dists[cur], step, dists[step], total)


    cur = step


print(total)


