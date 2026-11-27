# Welcome message (default parameter)

def greet_student(name, course="Python"):
    message  = f"Welcome {name} to the {course} class"
    return message 

print(greet_student("Sara"))
print(greet_student("Ali", "Django"))