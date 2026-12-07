num=int(input("Enter age : "))
if num >0:
    print("The number is positive")
elif num == 0:
    print("The number is zero")
else:
    print("The number is negative")

marks =int(input("Enter your marks:"))

if marks >=90:
    print("Grade :A+")
elif marks >= 80:
    print("Grade :A")
elif marks >= 70:
    print("Grade: B")
elif marks >=60:
    print("Grade C")
elif marks >=50:
    print("Grade D")
else:
    print("Grade: F(Fail)")