import re

with open("in.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()] 


at_pattern = re.compile(r"^([A-Z]+) is at (-?\d+),(-?\d+)$")
offset_pattern = re.compile(r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$")
between_pattern = re.compile(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$")

loc = {}

for line in lines:
    if m := at_pattern.match(line):
        name, x, y = m.groups()
        loc[name] = (int(x), int(y))

    elif m := offset_pattern.match(line):
        name, dx, dy, source = m.groups()
        loc[name] = (int(dx), int(dy), source)

    elif m := between_pattern.match(line):
        name, a, b = m.groups()
        loc[name] = (a, b)


def resolve(point):

    value = loc[point]

    if len(value) == 3:
        dx, dy, source = value
        ax, ay = resolve(source)
        return (ax + dx, ay + dy)

    elif isinstance(value[0], int):
        return value

    else:
        p1, p2 = value
        x1, y1 = resolve(p1)
        x2, y2 = resolve(p2)

        return ((x1 + x2) // 2, (y1 + y2) // 2)
    
x, y = resolve("SHOVEL")
print(f"{x},{y}")
