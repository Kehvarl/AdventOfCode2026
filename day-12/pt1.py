from collections import defaultdict, deque
from pprint import pprint

from networkx.classes import neighbors

with open("test.txt") as f:
    content = [x.strip() for x in f.readlines()]
    # content = [int(x) for x in f.readlines()]


rooms = {}

current = None
recurse = []
mundane = []
mode = 0

for line in content:
    if line == "":
        mode += 1
        continue

    if "Room" in line:
        if current:
            rooms[current] = [recurse, mundane]
        current = line[6]
        recurse = []
        mundane = []
        mode = 0

    if mode == 1:
        recurse.append(line)
    elif mode == 2:
        mundane.append(line)
if current:
    rooms[current] = [recurse, mundane]

def recursive_expand(plan, h):
    out = []
    for y, line in enumerate(plan):
        row = ""
        for rr in range(h):
            for r in line:
                row += rooms[r][0][rr]
            out.append(row)
            row = ""
    return out


plan = rooms["T"][0]
h = len(plan)
for _ in range(8):
    plan = recursive_expand(plan, h)
    print(len(plan))

shop = []
w = len(plan[0])
h = len(plan)
starts = []
exits = []

for y, line in enumerate(plan):
    row = ""
    for rr in range(h):
        for r in line:
            row += rooms[r][1][rr]
        if row[0] == '.':
            starts.append(len(shop))
        if row[-1] == '.':
            exits.append(len(shop))

        shop.append(row)
        row = ""

#pprint(shop)
#print(starts, exits)

grid = {}
for y, line in enumerate(shop):
    for x, space in enumerate(line):
        grid[(x,y)] = space == "."


neighbors = [(-1, 0), (1, 0), (0, -1), (0, 1)]
def bfs (map, start, w, exits):
    paths = []
    sx = 0
    sy = start
    visited = set()
    visited.add((sx, sy))
    Q = deque()
    Q.append((sx, sy, 0))
    while Q:
        rx, ry, dist = Q.popleft()
        for dir in neighbors:
            dx, dy = dir
            nx = rx + dx
            ny = ry + dy
            if nx == w and ny in exits:
                paths.append((nx, ny, dist+1))
            elif (nx, ny) in map and map[(nx, ny)] == True:
                if (nx, ny) not in visited:
                    visited.add((nx, ny))
                    Q.append((nx, ny, dist+1))
    return paths

for start in starts:
    print(bfs(grid, start, len(shop[0]), exits))