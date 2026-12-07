def math_operations():
    try:
        #input for addition
        a=int(input("Enter value for a: "))
        b=int(input("Enter value for b: "))
        result1=a+b
        print("Result after addition: ",result1)
        result2=a/b
        print("Result after division:",result2)
    except ZeroDivisionError:
        print("Value might be zero,please enter correct valuenext time.")
    except ValueError:
        print("Please enter valid numeric values.")
        raise ValueError("Please enter valid numeric values.")
    finally:
        print("This is a finally block...")
# main function  
if __name__ == "__main__":
     math_operations()
