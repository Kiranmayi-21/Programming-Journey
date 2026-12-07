empty_tuple = ()
print(empty_tuple) # Output: ()
# tuple_methods.py
# Tuple Built-in methods example program
# Different ways of reading elements in tuple
# Method-1: Initializing elements in a tuple
# t=(30,70,90,40,20,'amazon',True,34.55)
# Method-2: list to tuple converting
n = int(input("Enter no of elements in a list:"))
l = list() # empty list
for i in range(n):
e = input("Enter element:") # it reads string
l.append(e)
print("List elements are:", l)
# Converting list to tuple
t = tuple(l)
print("Tuple elements are:", t)
print("Type of t", type(t))
# Tuple methods
e = input("Enter existing element to find index:")
print("Element ", e, " is at index", t.index(e))
e = input("Enter existing element to find no of occurences:")
print("Element ", e, " ,", t.count(e), " times occured")