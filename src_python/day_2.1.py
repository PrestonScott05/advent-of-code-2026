colors = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

distance = 0
current = 'r'

print("Starting...")

with open('day_2_input.txt', 'r') as file:
    data = file.read().strip()
    

for c in data:
    if c == current:
        distance += 6
    
    distance += (colors[c] - colors[current]) % 6
    
    current = c
    
print(f"Distance: {distance}")