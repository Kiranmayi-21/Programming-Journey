# Basic list comprehension
squares = [x**2 for x in range(5)]
print(squares) # Output: [0, 1, 4, 9, 16]
# With condition (even numbers only)
even_squares = [x**2 for x in range(10) if x % 2 == 0]
print(even_squares) # Output: [0, 4, 16, 36, 64]

even = [x+2 for x in range(10) if x % 2 != 0]
print(even)
odd = [x+1 for x in range(10) if x % 2 == 0]
print(odd)
 


