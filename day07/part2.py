import re

with open("in.txt") as f:
    lines = [line.strip() for line in f]

at_pattern = re.compile(r"^([A-Z]+) is at (-?\d+),(-?\d+)$")
offset_pattern = re.compile(r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$")
between_pattern = re.compile(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$")

names = set(re.findall(r"\b[A-Z]+\b", "\n".join(lines)))
names.add("0,0")

parent = {a: a for a in names}
scale = {a: 1 for a in names}
offset = {a: (0, 0) for a in names}


def find(a):
    if parent[a] != a:
        root, s, (x, y) = find(parent[a])

        t = scale[a]
        dx, dy = offset[a]

        parent[a] = root
        scale[a] = t * s
        offset[a] = (t * x + dx, t * y + dy)

    return parent[a], scale[a], offset[a]


def union(a, b, k, d):
    ra, sa, (ax, ay) = find(a)
    rb, sb, (bx, by) = find(b)

    dx, dy = d

    dx = (k * bx + dx - ax) / sa
    dy = (k * by + dy - ay) / sa
    k = k * sb / sa

    parent[ra] = rb
    scale[ra] = k
    offset[ra] = (dx, dy)


rules = []
for line in lines:
    if m := at_pattern.match(line):
        a, x, y = m.groups()
        rules.append(([(a, 1)], (int(x), int(y))))

    elif m := offset_pattern.match(line):
        a, dx, dy, b = m.groups()
        rules.append(([(a, 1), (b, -1)], (int(dx), int(dy))))

    elif m := between_pattern.match(line):
        a, b, c = m.groups()
        rules.append(([(a, 2), (b, -1), (c, -1)], (0, 0)))


def simplify(terms, constant):
    coeff = {}
    x, y = constant

    for a, c in terms:
        root, s, (dx, dy) = find(a)

        x -= c * dx
        y -= c * dy

        if root != "0,0":
            coeff[root] = coeff.get(root, 0) + c * s

    coeff = {a: c for a, c in coeff.items() if c != 0}

    return coeff, (x, y)


while find("X")[0] != "0,0":
    seen = {}

    for terms, constant in rules:
        coeff, (x, y) = simplify(terms, constant)

        if not coeff:
            continue

        if len(coeff) == 1:
            (a, c), = coeff.items()

            union(a, "0,0", 1, (x / c, y / c))
            continue

        if len(coeff) == 2:
            (a, c), (b, v) = coeff.items()

            union(a, b, -v / c, (x / c, y / c))
            continue

        for a, c in coeff.items():
            dx, dy = x / c, y / c

            rhs = sorted((b, -v / c) for b, v in coeff.items() if b != a)

            factor = rhs[0][1]
            key = tuple((b, v / factor) for b, v in rhs)

            if key in seen:
                b, other_factor, (bx, by) = seen[key]
                k = factor / other_factor

                union(a, b, k, (dx - k * bx, dy - k * by))

            else:
                seen[key] = (a, factor, (dx, dy))

_, _, (x, y) = find("X")
print(f"{int(x)},{int(y)}")
