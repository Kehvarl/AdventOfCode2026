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
for t1 in trees:
    for t2 in trees:
        if t1 == t2:
            continue

        ty1, tx1 = t1
        ty2, tx2 = t2

        dy = ty2 - ty1
        dx = tx2 - tx1

        ty3 = ty2 + dx
        tx3 = tx2 - dy

        ty4 = ty3 - dy
        tx4 = tx3 - dx

        if ty1<=ty2 and tx1<tx2 and (ty3, tx3) in trees and (ty4,tx4) in trees:
            squares.add(frozenset([(ty1,tx1),(ty2,tx2),(ty3,tx3),(ty4,tx4)]))



pprint(squares)
print(len(squares))
