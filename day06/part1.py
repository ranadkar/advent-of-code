from collections import deque

with open("in.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()]


graph = {}

for line in lines:
    light, neighbors = line.split("-")
    light = int(light)

    graph.setdefault(light, set())

    for n in neighbors.split(","):
        n = int(n)

        graph[light].add(n)
        graph.setdefault(n, set()).add(light)


best_light = None
best_dist = float("inf")

for light in graph:
    dists = {light: 0}
    q = deque([light])

    while q:
        u = q.popleft()

        for v in graph[u]:
            if v not in dists:
                dists[v] = dists[u] + 1
                q.append(v)

    max_dist = max(dists.values())

    if max_dist < best_dist:
        best_distance = best_dist
        best_light = light

print(best_light)

