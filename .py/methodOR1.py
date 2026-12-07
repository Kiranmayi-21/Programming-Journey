class A:
    def show(self):
        self.a=40
        self.b=50
        self.c=self.a +self.b
        print("Addition:",self.c)
class B:
    def show(self):
        self.x=4
        self.y=5
        self.z=self.x * self.y
        print("Multiplication:", self.z)
# Object creation

"""a=A
b=B
a.show()
b.show()"""  

O=[A(),B()]
for a in O:
    a.show()
for b in O:
    b.show()
