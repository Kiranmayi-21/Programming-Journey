class Car:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
    def show_details(self):
        print(f"Car: {self.brand} {self.model}")
#creating objects (instances)
car1= Car("MARCEDES","BENZ")
car2= Car("TESLA","MODEL 3")
car1.show_details()
car2.show_details()
