num=5
i=1
fact=1
while(i<=5):
    fact=fact*i
    print(fact)
    i=i+1

num==int(input("Enter num:"))
i=1
while(i<=num):
    if i%2==0:
        print(i,end='')
    i=i+1

name="kiranmayi"
rev=''
length=len(name)-1
i=0
while(i<=length):
    rev=name[i]+rev
    i=i+1
print(rev)