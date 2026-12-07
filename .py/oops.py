#class definition (Blueprint)
class Student:
    def __init__(self,roll_no,name,grade):
        self.roll_no= roll_no           #attribute
        self.name=name
        self.grade=grade
#METHOD to display student details
    def display_info(self):
        print(f"Roll No: {self.roll_no}, name: {self.name}, Grade: {self.grade}")
# inheritance example - teacher class inherits from person
class Teacher:
    def __init__(self,name,subject):
        self.name=name
        self.subject=subject
    def display_info(self):
        print(f"Teacher: {self.name}, Subject: {self.subject}")
# polymorphism example- same function works for both student & teacher
    def show_details(person):
        person.display_info()
#MAIN PROGRAM
if __name__ == "__main__":
    #creating student objects (instances)
    s1=Student(101,"kiran","A")
    s2=Student(102,"rama","B")
    s3=Student(103,"madhu","C")

    #creating teacher object
    t1=Teacher("Mr.Madhu","python Trainer")

    # diaplaying details 
    show_details(s1)
    show_details(s2)
    show_details(s3)
    show_details(t1)
    


