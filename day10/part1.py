from collections import deque

with open("in.txt", "r") as f:
    lines = [line.strip() for line in f.readlines() if line.strip()]


def search(target, switches):
    q = deque()


    q.append(([0] * len(target), switches, 0))


    while(len(q) > 0):

        lights, remaining, num_press = q.popleft()

        for i, switch in enumerate(remaining):
            
            new_lights = lights[:]
            
            for bulb in switch:
                new_lights[bulb] = not new_lights[bulb]


            if new_lights == target:
                return num_press + 1

            q.append((new_lights, remaining[:i] + remaining[i+1:], num_press + 1))


total = 0

for line in lines:
    target, *switches, _ = line.split()
    target = [s == '#' for s in target[1:-1]]
    switches = [[int(s) for s in switch[1:-1].split(',')] for switch in switches]


    print(search(target, switches))
    total += search(target, switches)

print(total)

