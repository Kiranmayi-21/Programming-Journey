def div_numbers(a,b):
    if b ==0:
        raise ZeroDivisionError("can't divide by zero")
    return a/b
#main program
try:
    result=div_numbers(10,0)
    print("Result:",result)
except ZeroDivisionError as e:
    print("Exception occured:",e)
finally:
    print("This is an example of exception of doing timepass")

