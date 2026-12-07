class person:
    def __init__(self,name,age,college):
      self.name = name
      self.age = age
      self.college=college
    def myfunction(self):
             print("Hello I'm " + self.name and "my age is" +(self.age),"i study in" )
p1= person("kiran",17)
p1.myfunction()

