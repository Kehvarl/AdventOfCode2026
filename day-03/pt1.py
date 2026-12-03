from collections import defaultdict, deque
from pprint import pprint

with open("input.txt") as f:
    content = [x.strip() for x in f.readlines()]
    # content = [int(x) for x in f.readlines()]



squares = []

for y, v1 in enumerate(content):
    for x, v2 in enumerate(v1):
        if v2 == "#":
            for x2 in range(x+1, len(v1)):
                l = x2 - x
                if y + l >= len(content):
                    continue
                if v1[x2] == "#":
                    if content[y + l][x] == "#" and content[y + l][x2] == "#":
                        squares.append([[x, y],[x,y+l],[x2,y],[x2,y+l]])
pprint(squares)
print(len(squares))
