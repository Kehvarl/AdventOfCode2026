from collections import defaultdict, deque
from pprint import pprint

with open("input.txt") as f:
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

acc = 2026
for inst in content:
    _, inst = inst.split(" = ")
    if "if" in inst:
        cmd, test = inst.split (" if ")
        if process_test(test, acc):
            acc = process_cmd(cmd, acc)
    else:
        acc = process_cmd(inst, acc)

print(acc)