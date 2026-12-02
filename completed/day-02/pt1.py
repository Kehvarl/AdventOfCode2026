from collections import defaultdict, deque
from pprint import pprint

with open("input.txt") as f:
    content = [x.strip() for x in f.readlines()][0]
    # content = [int(x) for x in f.readlines()]

waypoints = ['r', 'o', 'y', 'g', 'b', 'v']

current = 0
path = []
for y, v1 in enumerate(content):
    next_w = current + 1
    while waypoints[next_w % len(waypoints)] != v1:
        next_w += 1
    current = next_w
    path.append(next_w)

print(path[-1])

