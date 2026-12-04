data = open('day3_input.txt').read().split()

trees = set()

rows = len(data)
cols = len(data[0])

print("Adding trees...")

for r in range(rows):
    for c in range(cols):
        if data[r][c] == '#':
            trees.add((r, c))

print("Counting squares...")
count = 0
for P in trees:
    for Q in trees:
        if P == Q:
            continue
        
        (a, b) = (Q[0] - P[0], Q[1] - P[1])
        
        
        
        C = (Q[0] + b, Q[1] - a)
        D = (P[0] + b, P[1] - a)
        
        if C in trees and D in trees:
            count += 1
print("Done.")
print("=====COUNT==========================")
print(count // 4)
