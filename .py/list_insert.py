list.insert(index, element)
print("Before insert:", L) # [2, 3, 6, 2, 2]
L.insert(3, 9) # Insert the number 9 at index 3
print("After insert(3, 9):", L) # [2, 3, 6, 9, 2, 2]
# Insert at the beginning
L.insert(0, 100)
print("After insert(0, 100):", L) # [100, 2, 3, 6, 9, 2, 2]
numbers = [1, 2, 4, 5]
numbers.insert(2, 3) # Insert 3 at index 2
print(numbers) # Output: [1, 2, 3, 4, 5]