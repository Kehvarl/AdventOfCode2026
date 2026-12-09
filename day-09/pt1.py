from collections import defaultdict, deque
from pprint import pprint

with open("test.txt") as f:
    content = [x.strip() for x in f.readlines()]
    # content = [int(x) for x in f.readlines()]


def symbol_cons(symbol):
    out = False
    if symbol == "F":
        out = [(x+1, y), (x, y-1)]
    elif symbol == "7":
        out = [(x-1, y), (x, y-1)]
    elif symbol == "L":
        out = [(x+1, y), (x, y+1)]
    elif symbol == "J":
        out = [(x-1, y), (x, y+1)]
    elif symbol == "|":
        out = [(x, y-1), (x, y+1)]
    elif symbol == "-":
        out= [(x-1, y), (x+1, y)]
    elif symbol == "#":
        out = False
    return out

def cons_symbol(cons):
    a, b = cons
    ax, ay = a
    bx, by = b
    out = ""

    if ax == bx:
        out = "-"
    elif ay == by:
        out = "|"
    elif ay > by and ax < bx:
        out = "F"
    elif ay > by and ax > bx:
        out = "7"
    elif ay < by and ax < bx:
        out = "L"
    elif ay < by and ax > bx:
        out = "J"

    return out

def can_connect (x, y, v, nx, ny, nv):
    if v == "#" or nv == "#":
        return False
    elif nv == "F" and (x < nx or y > ny):
        return False
    elif nv == "7" and (x > nx or y > ny):
        return False
    elif nv == "L" and (x < nx or y < ny):
        return False
    elif nv == "J" and (x > nx or y < ny):
        return False
    elif nv == "|" and (y == ny):
        return False
    elif nv == "-" and (x == nx):
        return False
    return True




grid = {}
obstructions = []

Neighbors = [(0, -1), (0, +1), (-1, 0), (+1, 0)]
Q = deque()
changed= True
while changed:
    changed = False
    Q.append([0,0])
    visited = set()
    while Q:
        x,y = Q.popleft()
        if content[y][x] != '.':
            grid[(x,y)] = content[y][x]#symbol_cons(content[y][x])
        visited.add((x, y))

        ok = []

        for n in Neighbors:
            dx, dy = n
            nx = x + dx
            ny = y + dy
            if ny < 0 or ny >= len(content) or nx < 0 or nx >= len(content[0]):
                continue
            if (nx, ny) not in visited:
                visited.add((nx, ny))
                Q.append([nx, ny])
            if (x,y) not in grid and can_connect(x, y, content[y][x], nx, ny, content[ny][nx]):
                ok.append([nx, ny])

        if len(ok) == 2:
            new_symbol = cons_symbol(ok)

            if grid.get((x, y)) != new_symbol:
                changed = True
                grid[(x, y)] = new_symbol


pprint(grid)

for y in range(len(content)):
    line = ""
    for x in range(len(content[0])):
        if (x,y) in grid:
            line += grid[(x,y)]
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
    v = grid[node]
    if v in costs:
        pfactor = 1 + y + (x*1000)
        cost += costs[v] * pfactor

print(cost)
