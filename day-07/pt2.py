from collections import defaultdict, deque
from pprint import pprint

with open("input.txt") as f:
    content = [x.strip() for x in f.readlines()]
    # content = [int(x) for x in f.readlines()]


def decoder (instruction):
    if  "at" in instruction:
        coords = [int(c) for c in instruction[3:].split(',')]
        return "coord", coords
    elif "from" in instruction:
        coords, node = instruction.split(" from ")
        coords = [int(c) for c in coords.split(',')]
        return "both", [coords, node]
    elif "between" in instruction:
        n1, n2 = rest[8:].split(" and ")
        return "ref", [n1, n2]

    return False


instructions = {}
for inst in content:
    id, rest = inst.split(" is ")
    instructions[id] = rest


Q = deque()
Q.append("X")
while Q:
    curr = Q.popleft()
    print(curr)
    if curr not in instructions:
        Q.append(curr)
        continue

    cmd, vals = decoder(instructions[curr])
    if cmd == "ref":
        Q.append(vals[0])
        Q.append(vals[1])
    elif cmd == "both":
        Q.append(vals[1])
