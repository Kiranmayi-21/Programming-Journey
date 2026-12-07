f1=0
f2=1
num=int(input("enter limit:"))
for i in range(1,num+1):
    print(f1,end=' ')
    f1,f2=f2,f1+f2

