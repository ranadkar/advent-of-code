

with open("in.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()] 

num_rows = len(lines)
num_cols = len(lines[0])

forest = []

for i, row in enumerate(lines):
    f_row = []
    for j, col in enumerate(row):
        if col == '#':
            f_row.append(j)

    forest.append(f_row)


# print(forest)

total = 0

for row, trees in enumerate(forest):
    if len(trees) < 2:
        continue

    for i, tree1 in enumerate(trees):
        for tree2 in trees[i+1:]:
            side = tree2 - tree1

            if row + side >= num_rows:
                break

            if lines[row + side][tree1] == '#' and lines[row + side][tree2] == '#':
                total += 1


print(total)





