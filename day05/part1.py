import re

with open("in.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()] 


line = lines[0]

pattern = r'\[(\*\d+|/\d+|\d+->\d+|oct|bksp|\d+)\]'
buttons = re.findall(pattern, line)


def calc(ops):
    res = 0

    for op in ops:
        if op == "oct":
            res = int(oct(res)[2:])

        elif op == "bksp":
            res //= 10

        elif op[0] == '*':
            res *= int(op[1:])

        elif op[0] == '/':
            res //= int(op[1:])

        elif "->" in op:
            a, b = op.split("->")
            res = int(str(res).replace(a, b))

        else:
            res = res * 10 + int(op)

    return res

values = set()

for b1 in buttons:
    values.add(calc([b1]))
    for b2 in buttons:
        values.add(calc([b1, b2]))
        for b3 in buttons:
            values.add(calc([b1, b2, b3]))


print(sum(values))


