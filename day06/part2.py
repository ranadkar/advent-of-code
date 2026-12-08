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


def bfs(light):
    dists = {light: 0}
    q = deque([light])

    while q:
        u = q.popleft()

        for v in graph[u]:
            if v not in dists:
                dists[v] = dists[u] + 1
                q.append(v)

    return dists


corners = [u for u in graph if len(graph[u]) == 2]

a = corners[0]
da = bfs(a)

b = min(corners[1:], key=lambda u: da[u])
db = bfs(b)

s = da[b]

coords = {}

for u in graph:
    x = (da[u] - db[u] + s) // 2
    y = (da[u] + db[u] - s) // 2
    coords[u] = (x, y)


def transform(point, swap, sx, sy):
    x, y = point

    if swap:
        x, y = y, x

    return sx * x, sy * y


for swap in [False, True]:
    for sx in [-1, 1]:
        for sy in [-1, 1]:
            x, y = transform(coords[1], swap, sx, sy)

            dx = 47 - x
            dy = 30 - y

            def orient(u):
                x, y = transform(coords[u], swap, sx, sy)
                return x + dx, y + dy

            if orient(2) == (29, 59) and orient(3) == (56, 35):
                x, y = orient(2026)
                print(f"{x},{y}")
