#list.extend(iterable)
L = [2, 3, 6] # Reset the list
LL = [33, 44, 66]
print("List L:", L) # [2, 3, 6]
print("List LL:", LL) # [33, 44, 66]
L.extend(LL)
print("After extend(LL):", L) # [2, 3, 6, 33, 44, 66]
# Difference between append and extend
L.append(LL)
print("After append(LL):", L) # [2, 3, 6, 33, 44, 66, [33, 44, 66]]
# Notice the entire list LL was added as a single element (a nested list).
list1 = [1, 2, 3]
list2 = [4, 5, 6]
list1.extend(list2)
print(list1) # Output: [1, 2, 3, 4, 5, 6]

