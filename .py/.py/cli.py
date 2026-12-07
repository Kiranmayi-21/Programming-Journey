import sys
print("Script name:",sys.argv[0])
print("Arguments:",sys.argv[1:])
#accessing individually
if len(sys.argv) == 5:
    name=sys.argv[1]
    age=sys.argv[2]
    Rollno=sys.argv[3]
    Address=sys.argv[4]
    print(f"Hello{name},you are {age} years old, your rollno is{Rollno},you are from{Address}")
else:
    print("<name> <age> <rollno> <address>")
