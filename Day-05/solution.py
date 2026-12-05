import re
import copy
from functools import cache

@cache
def calc_start(start, op):
    ret = start
    if op == "[bksp]":
        ret = int(ret/10)
    elif op == "[oct]":
        ret = int(oct(ret)[2:])
    elif op[1] == '*':
        ret = ret * int(op[2:-1])
    elif op[1] == '/':
        ret = int(ret / int(op[2:-1]))
    elif op[2] == '-':
        nstr = str(ret)
        from_str = op[1:2]
        to_str = op[-2:-1]
        nstr = nstr.replace(from_str, to_str)
        ret = int(nstr)
    else:
        ret = ret * 10 + int(op[1:-1])
    return ret

@cache
def calc_start_cap(start, op):
    ret = start
    if op == "[bksp]":
        ret = int(ret/10)
    elif op == "[oct]":
        ret = int(oct(ret)[2:])
    elif op[1] == '*':
        ret = ret * int(op[2:-1])
    elif op[1] == '/':
        ret = int(ret / int(op[2:-1]))
    elif op[2] == '-':
        nstr = str(ret)
        from_str = op[1:2]
        to_str = op[-2:-1]
        nstr = nstr.replace(from_str, to_str)
        ret = int(nstr)
    else:
        ret = ret * 10 + int(op[1:-1])
    if ret < 10000:
        return ret
    else:
        return start


def q1(maze):
    #print(maze)
    s = set()
    s.add(0)
    temp = s.copy()
    for i in range(3):
        for start in s:
            for op in maze:
                temp.add(calc_start(start, op))
        if s != temp:
            s = temp.copy()
    #print(sorted(s))
    return sum(s)

def q2(maze):
    s = set()
    s.add(0)
    temp = s.copy()
    while True:
        for start in s:
            for op in maze:
                temp.add(calc_start_cap(start, op))
        if s != temp:
            s = temp.copy()
        else:
            break
    return sum(s)

with open("./input.txt", "r") as file:
    maze = []
    for line in file:
        line = line.strip()
        maze = line.split(' ')
    print("part 1: ", q1(maze))
    print("part 2: ", q2(maze))
