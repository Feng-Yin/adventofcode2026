import re
import copy

def q1(maze):
    li = []
    for key in maze:
        li.append(key)
        if len(li) > 3:
            li = sorted(li, key=lambda x: maze[x], reverse=True)
            li = li[:3]
    return li[0] *li[1] * li[2]
    
def q2(maze):
    li = []
    for key in maze:
        li.append(key)
        if len(li) > 3:
            li = sorted(li, key=lambda x: maze[x], reverse=False)
            li = li[:3]
    return li[0] *li[1] * li[2]

with open("./input.txt", "r") as file:
    maze = {} 
    for line in file:
        line = line.strip()
        if int(line) in maze:
            maze[int(line)] += 1
        else:
            maze[int(line)] = 1
    print("part 1: ", q1(maze))
    print("part 2: ", q2(maze))
