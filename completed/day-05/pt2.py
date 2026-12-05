import itertools
from collections import defaultdict, deque
from pprint import pprint

with open("input.txt") as f:
    content = f.read().strip().split()

#print(content)

def can_be_first(b):
    out = False
    bt = b[1:-1]
    if bt == 'bksp':
        pass
    elif bt == 'oct':
        pass
    elif bt[0] == '*':
        pass
    elif bt[0] == '/':
        pass
    elif len(bt) > 2 and bt[1] == '-':
        pass
    else:
        out = True
    return out

def apply_button(b, value):
    bt = b[1:-1]
    if bt == "":
        pass
    elif bt == 'bksp':
        value = value[:-1]
        if value == '':
            value = '0'
    elif bt == 'oct':
        value = str(oct(int(value)))[2:]
    elif bt[0] == '*':
        tmp = int(bt[1])
        value = str(int(value) *  tmp)
    elif bt[0] == '/':
        tmp = int(bt[1])
        value = str(int(int(value) / tmp))
    elif len(bt) > 2 and bt[1] == '-':
        value = value.replace(bt[0], bt[3])
    else:
        value = str(int(value + bt))
    return value

def apply_limit(b, value):
    tmp = apply_button(b, value)
    if len(tmp) <= 4:
        return tmp
    return value


content.append("[]")

vals = set()
vals.add("0")
new = True
while new:
    new = False
    next_vals = vals.copy()
    for val in vals:
        for instr in content:
            new_val = apply_limit(instr, val)
            if new_val not in vals:
                new = True
                next_vals.add(new_val)
    vals = next_vals

print(vals)
total = 0
for v in vals:
    total += int(v)
print(total)
