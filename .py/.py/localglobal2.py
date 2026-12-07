x=10 #global variable
def my_function():
    global y #declares y as a global variable
    y=30
    x=20 #local variable
    print("Inside function x:",x)
    print("Inside function y:",y)
my_function()
#output: Inside function x:20
#output: Inside function y:30
print("Outside function x:",x)
print("Output function y:",y)
