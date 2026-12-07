#approach2.py
def sumop():
    #input
    a=float(input("Enter First Value:"))
    b=float(input("Enter Second Value:"))
    c=a+b #process
    d=a-b
    e=a*b
    if b==0:
        print("division by zero not possible")
    else:
        f=a/b
    #output
    print("Sum of({},{}) is={}".format(a,b,c))
    print("Sub of({},{}) is={}".format(d,a,b))
    print("mul of({},{}) is={}".format(e,a,b))
    print("div of({},{}) is={}".format(f,a,b))
    
    #or print("Sum of",a,"and",b," is=:"c)

#main program
sumop()
