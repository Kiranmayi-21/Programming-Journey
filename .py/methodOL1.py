class Calculator:
    def add(self,*args):
        return sum(args)
calc=Calculator()
print(calc.add(2,3))                #OUTPUT :5
print(calc.add(2,3,4,5,6))          #OUTPUT:20 