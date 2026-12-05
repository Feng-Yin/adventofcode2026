import re
import copy

cmap = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

def q1(maze):
    zone = 0
    distance = 0
    for char in maze:
        #print(char)
        while cmap[char] + 6 * zone <= distance:
            zone = zone + 1
        distance = cmap[char] + 6 * zone
            
    return distance
    
def q2(maze):
    fmap = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
    for char in maze:
        fmap[char] = fmap[char] + 1
    distance = 0
    last = "r"
    for char in ["r", "v", "b", "g", "y", "o"]:
        #print(fmap[char])
        if fmap[char] == 0:
            continue
        if last == char:
            distance = distance + 6 * fmap[char]
        else:
            nextjump = cmap[char] - cmap[last]
            if nextjump < 0:
                nextjump = nextjump + 6
            distance = nextjump + 6 * (fmap[char] - 1) + distance
            last = char
    return distance

with open("./input.txt", "r") as file:
    maze = ""
    for line in file:
        line = line.strip()
        maze = line
    print("part 1: ", q1(maze))
    print("part 2: ", q2(maze))
