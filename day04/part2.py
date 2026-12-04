
with open("in.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()] 

line = "".join(lines)

total = 0

pattern = ['?']
i = 0
j = 0

while j < len(line):

    if pattern[i] == line[j] or line[j] == '?':
        j += 1
        i = (i + 1) % len(pattern)

    elif pattern[i] == '?':
        pattern[i] = line[j]
        j += 1
        i = (i + 1) % len(pattern)

    else:
        pattern = ['?'] * (len(pattern) + 1)
        j = 0
        i = 0

total += len(pattern)

print(total)
