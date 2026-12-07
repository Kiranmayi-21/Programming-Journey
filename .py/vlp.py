#vlp.py
#variables length parameters(or)argument
def ck(*names): 
    for n in names:
        print("Hello,{}".format(n))

#function calls
ck("Hyderabad","Secunderabad")
ck("Chennai")
ck("Village","Town","City")
