# Student Report

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def grade(self):
        avg = self.average()
        if avg >= 80:
            return "A"
        elif avg >= 70:
            return "B"
        elif avg >= 60:
            return "C"
        else:
            return "F"

    def report(self):
        avg = self.average()
        grade = self.grade()
        return (f"Student Name: {self.name}\nAverage Marks: {avg:.2f}\nGrade: {grade}")

student1 = Student("Muhammad Mohsin Nehan", [92, 97, 95])
print(student1.report())


