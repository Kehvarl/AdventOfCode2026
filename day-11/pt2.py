from collections import defaultdict, deque
from pprint import pprint

with open("test.txt") as f:
    content = [x.strip() for x in f.readlines()]
    # content = [int(x) for x in f.readlines()]


def process_cmd(c, accumulator):
    a,c1,b = c.split(" ")
    if a == "acc":
        a = accumulator
        b = int(b)
    elif b == "acc":
        a = int(a)
        b = accumulator

    print(a, c1, b)
    if c1 == "-":
        return a - b
    elif c1 == "+":
        return a + b
    else:
        print("Unknown Command: ", cmd)
        return 0

def process_test(t, accumulator):
    a,t1,b = t.split(" ")
    if a == "acc":
        a = accumulator
        b = int(b)
    elif b == "acc":
        a = int(a)
        b = accumulator

    if t1 == "<":
        return a < b
    elif t1 == ">":
        return a > b
    else:
        print("Unknown Command: ", t)
        return False

limit = 10**30
valid = [(2026, 2026)]

for inst in reversed(content):
    _, inst = inst.split(" = ")
    liml, limh = -limit, limit

    if "if" in inst:
        cmd, test = inst.split (" if ")
        a,t,b = test.split(" ")
        if t == "<":
            limh = int(b) - 1
        elif t == ">":
            liml = int(b) + 1
    else:
        a, c, b = inst.split(" ")
        if a == "acc":
            a = accumulator
            b = int(b)
        elif b == "acc":
            a = int(a)
            b = accumulator
    for v1, v2 in valid:
        a1 = v1 + int(a)
        b1 = v2 + int(b)

print(acc)