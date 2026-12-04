from collections import defaultdict

lines = open("day4_input.txt").read().split()

big_line = ""
for line in lines:
    big_line += line.strip()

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

result = 0
for p in range(1, len(big_line) + 1):
    if works(big_line, p):
        result = p
        break

print(result)
    