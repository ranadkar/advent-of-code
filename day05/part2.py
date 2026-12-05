import re

with open("in.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()] 


line = lines[0]

pattern = r'\[(\*\d+|/\d+|\d+->\d+|oct|bksp|\d+)\]'
buttons = re.findall(pattern, line)


def calc(n, op):
    res = n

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

    return res if res <= 9999 else n

values = set()
st = [0]

while st:
    n = st.pop()

    for b in buttons:
        res = calc(n, b)

        if res not in values:
            values.add(res)
            st.append(res)

        
print(sum(values))


