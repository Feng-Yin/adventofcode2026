import re
import copy

def check_ins(ins, line):
    #rep = int(len(line)/len(ins)) + 1
    #ins = ins * rep
    #print(ins)
    #print(line)
    for i in range(len(ins)):
        char = ins[i]
        #print("char", char, i)
        for li in range(i, len(line), len(ins)):
            if li + len(ins) > len(line) - 1:
                #print("exceed")
                break
            n_char = line[li + len(ins)]
            #print("n_char", n_char, li + len(ins))
            if char == n_char or n_char == '?':
                continue
            elif char == '?':
                char = n_char
            else:
                return False
    return True
            

def uniqueChars(line):
    s = set()
    for char in line:
        if char != '?':
            s.add(char)
    #print(s)
    return len(s) 

def q1(maze):
    ret = 0
    for line in maze:
        start = max(1, uniqueChars(line))
        #print(start)
        for ins in range(start, len(line) + 1):
            if ins == len(line) or check_ins(line[0:ins], line):
                #print(ins)
                ret = ret + ins
                break
    return ret
    
def q2(maze):
    return q1([''.join(maze)])
    

with open("./input.txt", "r") as file:
    maze = []
    for line in file:
        line = line.strip()
        maze.append(line)
    print("part 1: ", q1(maze))
    print("part 2: ", q2(maze))
