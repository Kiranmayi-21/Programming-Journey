#kwd_arguments.py
def disempinfo(eno,ename,sal,dsg):
    print("{}\t{}\t{}\t{}".format(eno,ename,sal,dsg))
#main program
print("-"*50)
print("Empno\tName\tSal\tDesg")
print("-"*50)
disempinfo(111,"Kiran",sal=5.6,dsg="TR")
disempinfo(112,"Madhu",sal=6.7,dsg="SE")
disempinfo(113,"Sree",sal=5.4,dsg="TR")
disempinfo(114,"Madhu",sal=4.4,dsg="JG")
print("-"*50)
