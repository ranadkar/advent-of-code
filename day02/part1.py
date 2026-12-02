

with open("in.txt", "r") as f:
    steps = f.read().strip()


colors = "roygbv"
dists = {c: i for i, c in enumerate(colors)}

cur = "r"
total = 0
for step in steps:
    if dists[step] <= dists[cur]:
        print("jump")
        total += len(colors)

    total += dists[step] - dists[cur]
    
    print(cur, dists[cur], step, dists[step], total)


    cur = step


print(total)


