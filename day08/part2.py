with open("in.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()]

seed = list(lines[0].split()[-1])
start = int(lines[1].split()[-1]) - 1 + 100000000000000
length = int(lines[2].split()[-1])


def bt(i):
    m = len(seed)

    if i < m:
        return seed[i]

    n = int(((1 + 8 * (i - m)) ** 0.5 - 1) / 2) + 1

    prev = m + n * (n - 1) // 2
    og = 2 * n - 2 - i + prev

    return bt(og)


password = [bt(i) for i in range(start, start + length)]
print("".join(password))

