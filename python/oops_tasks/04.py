# Count the objects

class Student:
    count = 0  

    def __init__(self, name):
        self.name = name
        Student.count += 1  

student1 = Student("Mohsin")
student2 = Student("Ali")
student3 = Student("Babar")
student4 = Student("Nehan")

print(f"Number of students created: {Student.count}")

