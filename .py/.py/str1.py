for i in range(5):
    print("*")
for i in range(5):
    print("*",end="")
#inner=coloumn, outer=row
for i in range(5):
    for j in range(5):
        print("*",end=" ")
    print()
for i in range(5):
    for j in range(5):
        print("$ ",end=" ")
    print()
for i in range(5):
    for j in range(i+1):
        print("*",end=" ")
    print()
for i in range(4):
    for j in range(i,4):
        print("*",end=" ")
    print()
    
for i in range(3):
    for j in range(3-i):
        print("*",end=" ")
    print()

for i in range(5):
    for j in range(5-i):
        print(" ",end=" ") 
    for j in range(i+1):
        print("*",end=" ")
    for j in range(i):
        print("*",end=" ")
    print()

for i in range(5):
    for j in range(i+1):
        print(" ",end=" ") 
    for j in range(5-i):
        print("*",end=" ")
    for j in range(i,4):
        print("*",end=" ")
    print()

#hour glass
for i in range(5):
    for j in range(i+1):
        print(" ",end=" ") 
    for j in range(5-i):
        print("*",end=" ")
    for j in range(i,4):
        print("*",end=" ")
    print()
for i in range(5):
    for j in range(5-i):
        print(" ",end=" ") 
    for j in range(i+1):
        print("*",end=" ")
    for j in range(i):
        print("*",end=" ")
    print()



