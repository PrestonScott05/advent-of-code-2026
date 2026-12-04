from collections import defaultdict

lines = open("day4_input.txt").read().split()


def works(line, p):
    groups = defaultdict(list)
    for i in range(len(line)):
        if line[i] == '?':
            continue
        if len(groups[i%p]) == 0:
            groups[i%p].append(line[i])
        if line[i] not in groups[i%p]:
            return False
    return True

print("Starting...")

total_instructions = 0

for line in lines:
    n = len(line)
    for p in range(1, n+1):
        if works(line, p):
            total_instructions += p
            break
            
print(f"TOTAL INSTRUCTIONS: {total_instructions}")
        
        



        