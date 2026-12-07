list.sort() # Ascending order
list.sort(reverse=True) # Descending order
L = [2, 3, 6, 8, 2, 9, 2, 3] # Reset the list
print("Before sort:", L) # [2, 3, 6, 8, 2, 9, 2, 3]
L.sort()
print("After sort():", L) # [2, 2, 2, 3, 3, 6, 8, 9]
L.sort(reverse=True)
print("After sort(reverse=True):", L) # [9, 8, 6, 3, 3, 2, 2, 2]
numbers = [3, 1, 4, 1, 5, 9, 2]
numbers.sort()
print(numbers) # Output: [1, 1, 2, 3, 4, 5, 9]
numbers.sort(reverse=True)
print(numbers) # Output: [9, 5,]