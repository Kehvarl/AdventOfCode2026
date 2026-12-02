from collections import defaultdict, deque
from pprint import pprint

with open("input.txt") as f:
    content = [x.strip() for x in f.readlines()][0]
    # content = [int(x) for x in f.readlines()]

waypoints = ["r", "o", "y", "g", "b", "v"]

current = 0
path = []

while len(content) > 0:
    for n in [6, 5, 4, 3, 2, 1]:
        if waypoints[(current + n) % len(waypoints)] in content:
            #print(content, current, n, waypoints[(current + n) % len(waypoints)] )
            content = content.replace(waypoints[(current + n) % len(waypoints)], '', 1)
            path.append(waypoints[(current + n) % len(waypoints)])
            current += n
            break

print(path)
print(current)


