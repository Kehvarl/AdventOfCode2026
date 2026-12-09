from collections import defaultdict, deque
from math import isqrt
from pprint import pprint

with open("input.txt") as f:
    content = [x.strip() for x in f.readlines()]
    # content = [int(x) for x in f.readlines()]

_, seed = content[0].split(": ")
_, start = content[1].split(": ")
start = int(start)
start2 = 100000000000000 + start
_, length = content[2].split(": ")
length = int(length)


def get_char(i):
    while i >= len(seed):
        x = i - len(seed)
        n = (isqrt(8 * x + 1) + 1) // 2
        offset = x - n * (n - 1) // 2
        i = 2 * n - 2 - offset
    return seed[i]

def char_at(k):
    while k > len(seed):
        offset = k - len(seed)
        step = round((2 * offset) ** 0.5)
        k = step * (step + 3) // 2 - offset
    return seed[k - 1]

password = ""
for i in range(start2 - 1, start2 -1 + length):
    password += char_at(i)
print(password)