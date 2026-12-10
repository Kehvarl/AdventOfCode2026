from collections import defaultdict, deque
from pprint import pprint

with open("input.txt") as f:
    content = [x.strip() for x in f.readlines()]
    # content = [int(x) for x in f.readlines()]

maps = []

curr= {}
robots = []
safe = []
w = 0
h = 0

for y, v1 in enumerate(content):
    if v1 == "":
        maps.append([w, h, curr, robots, safe])
        curr = {}
        robots = []
        safe = []
        w = 0
        h = 0
        continue
    h += 1
    w = len(v1)
    for x, v2 in enumerate(v1):
        if v2 == "@":
            robots.append((x,y))
        elif v2 == "S":
            safe.append((x,y))
        elif v2 == "#":
            curr[(x,y)] = False
        else:
            curr[(x, y)] = True

maps.append([w, h, curr, robots, safe])

#for m in maps:
#    print(m)

commands = {
    "L": (-1, 0,),
    "R": (1, 0,),
    "U": (0, -1),
    "D": (0, 1)
}

def dfs (map, robot, safe):
    paths = []
    rx, ry = robot
    visited = set()
    visited.add((rx, ry))
    Q = deque()
    Q.append((rx, ry, "S", 0))
    while Q:
        rx, ry, path, dist = Q.popleft()
        #visited.add((rx, ry))
        for dir in commands:
            dx, dy = commands[dir]
            nx = rx + dx
            ny = ry + dy
            if (nx, ny) in safe:
                paths.append((nx, ny, path+dir, dist+1))
            elif (nx, ny) in map and map[(nx, ny)] == True:
                if (nx, ny) not in visited:
                    visited.add((nx, ny))
                    Q.append((nx, ny, path+dir, dist+1))
    return paths
product = 1
for curr in maps:
    total = 0
    w, h, m, rs, s = curr
    #print(w, h, m, r, s)
    for r in rs:
        #print(dfs(m, r, s))
        sx, sy, p, l = dfs(m, r, s)[0]
        total += l
    print(total)
    product *= total

print(product)