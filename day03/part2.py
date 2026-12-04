

with open("in.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()] 

num_rows = len(lines)
num_cols = len(lines[0])

forest = []

for i, row in enumerate(lines):
    for j, col in enumerate(row):
        if col == '#':
            forest.append((i, j))



total = 0

for i, (x1, y1) in enumerate(forest):
    for (x2, y2) in forest[i+1:]:
        dy = y2 - y1
        dx = x2 - x1

        x3 = x1 - dy
        y3 = y1 + dx

        x4 = x2 - dy
        y4 = y2 + dx

        if (x3, y3) in forest and (x4, y4) in forest:
            total += 1
            

print(total / 2)

