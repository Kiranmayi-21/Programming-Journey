class Dog:
    def sound(self):
        print("Bow! Bow!")
class Cat:
    def sound(self):
        print("Meow! Meow!")
for animal in (Dog(),Cat()):
    animal.sound()