from collections import defaultdict

offsets = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

print("Starting...")

with open('day_2_input.txt', 'r') as file:
    data = file.read().strip()
    
print("Counting...\n")

counts = defaultdict(int)
for c in data:
    counts[c] += 1
    print(".")

print('\n')

current = 'r'
distance = 0

print("Calculating distance...\n")
for i in range(len(data)):
    for j in range(6):
        candidate = (offsets[current] - j) % 6
        character = 'roygbv'[candidate]
        
        if counts[character] > 0:
            counts[character] -= 1

            if character == current:
                distance += 6
            else: 
                distance += (offsets[character] - offsets[current]) % 6
            
            current = character
            break
        
         
print("DISTANCE==================================\n")
print(distance)