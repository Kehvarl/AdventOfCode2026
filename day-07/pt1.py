from collections import defaultdict, deque
from pprint import pprint

with open("input.txt") as f:
    content = [x.strip() for x in f.readlines()]
    # content = [int(x) for x in f.readlines()]

grid = {}
instructions = deque(content)

while instructions:
    inst = instructions.popleft()
    id, rest = inst.split(" is ")
    if  "at" in rest:
        coords = [int(c) for c in rest[3:].split(',')]
        grid[id] = (coords[0], coords[1])
    elif "from" in rest:
        coords, node = rest.split(" from ")
        coords = [int(c) for c in coords.split(',')]
        if node in grid:
            (nx, ny) = grid[node]
            grid[id] = (nx + coords[0], ny + coords[1])
        else:
            instructions.append(inst)
    elif "between" in rest:
        n1, n2 = rest[8:].split(" and ")
        if n1 in grid and n2 in grid:
            (n1x, n1y) = grid[n1]
            (n2x, n2y) = grid[n2]
            nx = (n1x + n2x) / 2
            ny = (n1y + n2y) / 2
            grid[id] = (nx, ny)
        else:
            instructions.append(inst)

    if "SHOVEL" in grid:
        break

#pprint(grid)
if "SHOVEL" in grid:
    print(grid["SHOVEL"])