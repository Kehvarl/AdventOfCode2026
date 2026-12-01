from collections import defaultdict, deque
from pprint import pprint

with open("input.txt") as f:
    #content = [x.strip() for x in f.readlines()]
    content = [int(x) for x in f.readlines()]

types = defaultdict(int)
for v in content:
    types[v] += 1

print(types)
best = sorted(types.items(),key=lambda item: item[1])[-3:]
print(best)
product = 1
for t in best:
    product *= t[0]
print(product)
