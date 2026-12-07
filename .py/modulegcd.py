import math as m,random as r
#GCD
x=int(input("Enter 1st value: "))
y=int(input("Enter 2nd value:"))
print("GCD of",x,"and ",y,"is:",m.gcd(x,y))
#random numbers between  range: 100,200: randint()
print("Rand num b/w 100,200 is: ",r.randint(100,200))
print("Rand num b/w 10,100 is:",r.randrange(10,100,10))
print("Random num b/w 0,1 is:",r.random())


from math import sqrt,factorial
from random import randint

#square root
n=int(input("Enter n for square root: "))
print("square root is: ",sqrt(n))
#random numbers : 100,500
print("Rand num is: ",randint(100,500))

n=int(input("Enter n flor factorial:"))
print("Factorial is:",factorial(n))



#s4.approach
#Approach4,function with alias names
from math import sqrt,factorial
from random import randint as ri, random as rd

#square root
n=int(input("Enter n for square root: "))
print("square root is: ",sqrt(n))

#random numbers b/w 100,500
print("Rand num is 100-500 is:",ri(100,500))

#random numbers b/w 0-1
print("random numbers 0-1 is:", rd())



