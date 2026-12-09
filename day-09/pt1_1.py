from collections import defaultdict, deque
from pprint import pprint

with open("test.txt") as f:
    content = [x.strip() for x in f.readlines()]
    # content = [int(x) for x in f.readlines()]

dirs = {
    'u': ["|", "F", "7"],
    'd': ["|", "L", "J"],
    'l': ["-", "L", "F"],
    'r': ["-", "J", "7"]
}

connections = {
    "|": {(0,-1), (0,1)},
    "-": {(-1,0), (1,0)},
    "F": {(1,0), (0,1)},
    "7": {(-1,0), (0,1)},
    "L": {(1,0), (0,-1)},
    "J": {(-1,0), (0,-1)}
}

def valid_connection(x, y, symbol, content):
    height = len(content)
    width = len(content[0])

    for dx, dy in connections[symbol]:
        nx, ny = x + dx, y + dy

        if not (0 <= nx < width and 0 <= ny < height):
            return False

        neighbor = content[ny][nx]

        if neighbor == "#":
            return False

        if neighbor in connections:
            if (-dx, -dy) not in connections[neighbor]:
                return False

    return True

grid = defaultdict(list)

for y, v1 in enumerate(content):
    for x, v2 in enumerate(v1):
        if v2 != '.':
            grid[(x,y)] = v2
        else:
            for connection in connections:
                if valid_connection(x, y, connection, content):
                    grid[(x, y)].append(connection)

#count connections into each cell
#Any unknown cell with 2 connections, set to connect those 2.
neighbors = [('u', 0, -1), ('d', 0, +1), ('l', -1, 0), ('r', +1, 0)]
symbols = {
    ('r', 'l'): '-',
    ('l', 'r'): '-',
    ('u', 'd'): '|',
    ('d', 'u'): '|',
    ('r', 'u'): 'L',
    ('u', 'r'): 'L',
    ('r', 'd'): 'F',
    ('d', 'r'): 'F',
    ('u', 'l'): 'J',
    ('l', 'u'): 'J',
    ('l', 'd'): '7',
    ('d', 'l'): '7'
}

changed = True
while changed:
    changed = False
    for y in range(len(content)):
        for x in range(len(content[0])):
            if len(grid[(x,y)]) > 1:
                cons = []
                for n in neighbors:
                    dir, dx, dy = n
                    nx = x + dx
                    ny = y + dy
                    if (nx, ny) in grid and len(grid[(nx, ny)]) == 1:
                        val = grid[(nx, ny)][0]
                        #print(nx, ny, val)
                        if val in dirs[dir]:
                            cons.append(dir)

                if len(cons) == 2:
                    grid[(x,y)] = [symbols[(cons[0], cons[1])]]
                    changed = True





#pprint(grid)
for y in range(len(content)):
    line = ""
    for x in range(len(content[0])):
        if (x,y) in grid:
            if len(grid[(x,y)]) == 1:
                line += grid[(x,y)][0]
            else:
                line += "." #str(len(grid[(x,y)]))
        else:
            line += " "
    print(line)

costs = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

cost = 0
for node in grid.keys():
    x, y = node
    if len(grid[node]) > 1:
        continue
    v = grid[node][0]
    if v in costs:
        pfactor = 1 + y + (x*1000)
        cost += costs[v] * pfactor

print(cost)