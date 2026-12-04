input = open("day3_input.txt").read().split()

ROW_LEN = len(input)
COL_LEN = len(input[0])

count = 0

print("Starting")

for r in range(ROW_LEN):
    for c in range(COL_LEN):
        if input[r][c] != '#':
            continue
        
        for d in range(1, min(ROW_LEN - r, COL_LEN - c)):
        
            if input[r][c+d] == '#' and input[r+d][c] == '#' and input[r+d][c+d] == '#':
                count += 1


print("====SQUARES===============")
print(count)
