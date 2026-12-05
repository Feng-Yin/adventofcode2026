import re
import copy

def q1(maze):
    tmap = {}
    klist = []
    y = 0
    x = 0
    ret = 0
    for line in maze:
        #print(line)
        x = 0
        for char in line:
            if char == '#':
                tmap[(x,y)] = 1
                klist.append((x, y))
            x = x + 1
        y = y + 1
    max_y = len(maze) - 1
    max_x = len(maze[0]) - 1
    #print(klist)
    for cx, cy in klist:
        dis = min(max_x - cx, max_y - cy)
        if dis == 0:
            continue;
        #print(dis)
        for r in range(dis):
            if (cx + r + 1, cy) in tmap and (cx, cy + r + 1) in tmap and (cx + r + 1, cy + r + 1) in tmap:
                ret = ret + 1
    return ret
    
def q2(maze):
    tmap = {}
    klist = []
    y = 0
    x = 0
    ret = 0
    for line in maze:
        #print(line)
        x = 0
        for char in line:
            if char == '#':
                tmap[(x,y)] = 1
                klist.append((x, y))
            x = x + 1
        y = y + 1
    max_y = len(maze) - 1
    max_x = len(maze[0]) - 1
    #print(klist)
    for cx, cy in klist:
        dis = min(max_x - cx, max_y - cy)
        dis_m = max(max_x - cx, max_y -cy)
        if dis == 0:
            continue;
        #print(dis)
        for r in range(dis):
            if (cx + r + 1, cy) in tmap and (cx, cy + r + 1) in tmap and (cx + r + 1, cy + r + 1) in tmap:
                ret = ret + 1
        for rm_x in range(dis_m):
            for rm_y in range(dis_m):
                x_offset = rm_x + 1
                y_offset = rm_y + 1
                if (cx + x_offset, cy + y_offset) in tmap and (cx + x_offset - y_offset, cy + y_offset + x_offset) in tmap and  (cx - y_offset, cy + x_offset) in tmap:
                    ret = ret + 1
            
    return ret

with open("./input.txt", "r") as file:
    maze = []
    for line in file:
        line = line.strip()
        maze.append(line)
    print("part 1: ", q1(maze))
    print("part 2: ", q2(maze))
