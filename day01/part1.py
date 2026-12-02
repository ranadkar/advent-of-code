

with open("in.txt", "r") as f:
    lines = [op.strip() for op in f.readlines()]
    ids = [int(s) for s in lines]


counts = {}
for id in ids:
    counts[id] = counts.get(id, 0) + 1



ordered = sorted(counts, key=counts.get)
print(ordered[-1] * ordered[-2] * ordered[-3])
    
