# The actual password is the number of times the dial is left pointing at 0 after any rotation in the sequence.
import math
n = 50 # starting number
i = 0 # number of times dial is at 0
delta_n = 0
with open("D:\\Documents\\CodingandProg\\py\\2025\\day1input.txt") as input:
    for line in input:
        if line[0] == "L": # Look at first letter and assign + to R and - to L.
            delta_n=int("-"+line[1:])
            delta_n = delta_n-100*math.ceil(delta_n/100) # subtract the number of full rotations from the total change, rounded up (b/c negative)
        else: 
            delta_n=int(line[1:])
            delta_n = delta_n-100*math.floor(delta_n/100) # subtract the number of full rotations from the total change, rounded down
        n = n+delta_n
        if n<0:
            n+=100
        elif n>100:
            n-=100
        elif n==100 or n==0: # if n = 0 or 100 (essentially 0), then increase i by 1 and set n to 0
            n=0
            i+=1
print(i)
# part 2
n = 50 # starting number
i = 0 # number of times dial is at 0
delta_n = 0
with open("D:\\Documents\\CodingandProg\\py\\2025\\day1input.txt") as input:
    for line in input:
        if line[0] == "L": # Look at first letter and assign + to R and - to L.
            delta_n=int("-"+line[1:])
            full_turn = -math.ceil(delta_n/100) # subtract the number of full rotations from the total change, rounded up (b/c negative)
            delta_n = delta_n + full_turn*100
        else: 
            delta_n=int(line[1:])
            full_turn=math.floor(delta_n/100) # subtract the number of full rotations from the total change, rounded down
            delta_n = delta_n - 100*full_turn
        i+=full_turn
        if n==0:
            prev_n=True
        else:
            prev_n=False
        n = n+delta_n
        print(n)
        if n<0:
            n+=100
            i+=1
        elif n>100:
            n-=100
            i+=1
        elif n==100 or n==0: # if n = 0 or 100 (essentially 0), then increase i by 1 and set n to 0
            n=0
            i+=1
        print(full_turn,i,n)
print(i) # 3846 too low, 5427 too low