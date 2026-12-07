a=[1, 2, 3]
b = [1, 2, 3] # A new, separate list with the same values
c = a # c points to the *same object* as a
print(a == b) # True (values are equal)
print(a is b) # False (but they are different objects in memory)
print(a is c) # True (both a and c point to the same list)
# Special Case with Small Integers and Strings:
# Python optimizes memory for small integers and common strings,
# so they might point to the same object.
x = 256
y = 256
print(x is y) # True (Due to interning)
x = 257
y = 257
print(x is y) # False (This may vary by interpreter)
# The safe bet is to use `is` only for None, True, False.
print(x is None) # Correct usage