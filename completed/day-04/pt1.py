from collections import defaultdict, deque
from pprint import pprint

with open("input.txt") as f:
    content = [x.strip() for x in f.readlines()]
    # content = [int(x) for x in f.readlines()]

def is_valid(barcode, sublength):
    groups = []
    for _ in range(sublength):
        groups.append([])

    for index, char in enumerate(barcode):
        groups[index % sublength].append(char)

    for group in groups:
        values = set()

        for char in group:
            if char != '?':
                values.add(char)

        if len(values) > 1:
            return False

    return True

patterns = []
lengths = []

for code in content:
    length = 1
    while True:
        if is_valid(code, length):
            #patterns.append(code[:length])
            lengths.append(length)
            break
        else:
            length += 1


print(lengths)
print(sum(lengths))

#print(len(patterns))

