class Vehicle:   #SUPERCLASS OR PARENTCLASS
    def move(self):
        print("This vehicle is moving.")
class Car(Vehicle):    #SUB-CLASS OR CHILD CLASS
    def honk(self):
        print("toew toeww!")
c=Car()
c.move()
c.honk()   