order = ['r', 'o', 'y', 'g', 'b', 'v']

positions = {value: i for i, value in enumerate(order)}

n = len(order)

with open("input-day-2.txt", "r") as file:
    inputs = list(file.read().strip())

sequence = [order[0]] + inputs

forward_distance = [
    (positions[b] - positions[a]) % n or n 
    for a, b in zip(sequence, sequence[1:])
]

original_distance = sum(forward_distance)

arranged = sorted(inputs, key=lambda x: -(order.index(x) or n))

sequence = [order[0]] + arranged

rearranged_distance = sum(
    (order.index(b) - order.index(a)) % n or n
    for a, b in zip(sequence, sequence[1:])
)

print("Original distance:", original_distance)
print("Rearranged distance:", rearranged_distance)