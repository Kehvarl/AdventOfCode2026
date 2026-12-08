from collections import defaultdict, deque
from pprint import pprint

with open("input.txt") as f:
    content = [x.strip() for x in f.readlines()]
    # content = [int(x) for x in f.readlines()]

_, seed = content[0].split(": ")
_, start = content[1].split(": ")
start = int(start)
_, length = content[2].split(": ")
length = int(length)

password = seed
step = 1
while len(password) < start + length:
    append = password[step-1:step-1+step]
    #print(append)
    password += append[::-1]
    step += 1

print(password[start-1: start-1+length])