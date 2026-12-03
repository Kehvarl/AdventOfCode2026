from collections import defaultdict, deque
from pprint import pprint

with open("input.txt") as f:
    content = [x.strip() for x in f.readlines()]
    # content = [int(x) for x in f.readlines()]

trees = []
for y, v1 in enumerate(content):
    for x, v2 in enumerate(v1):
        if v2 == "#":
            trees.append((y, x))


squares = set()
for (y, x) in trees:
    for a in range(len(content)):
        for b in range(len(content[0])):
            if a == 0 and b ==0:
                continue

            #print([(y,x),(y+a,x+b),(y+a+b,x+b-a),(y+b,x-a)])
            if (y+a,x+b) in trees:
                if (y+a+b,x+b-a) in trees:
                    if (y+b,x-a) in trees:
                        squares.add(frozenset([(y,x),(y+a,x+b),(y+a+b,x+b-a),(y+b,x-a)]))


pprint(squares)
print(len(squares))
