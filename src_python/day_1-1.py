import sys
from collections import defaultdict

print("Ready to go? Enter your input file!")

filename = input()

print(f"Got it. You entered: {filename}")

counts = defaultdict(int)

with open(filename, 'r') as file:
    for line in file:
        current = int(line)
        counts[current] += 1
    

counts_sorted = sorted(counts, key=lambda x: counts[x], reverse=True)

top3 = counts_sorted[:3]

product = 1
for n in top3:
    product *= n


print(f"RESULT (MOST OCCURING): {product}")

bottom_3 = counts_sorted[-3:]

product = 1
for n in bottom_3:
    product *= n
    
print(f"RESULT (LEAST OCCURING): {product}")