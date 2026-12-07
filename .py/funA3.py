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
    return("Sum of({},{}) is={}\n"
          "Sub of({},{}) is={}\n"
          "mul of({},{}) is={}\n"
          "div of({},{}) is={}\n").format(a,b,c,a,b,d,a,b,e,a,b,f)
    
    #or print("Sum of",a,"and",b," is=:"c)

#main program
result=sumop()
print(result)
