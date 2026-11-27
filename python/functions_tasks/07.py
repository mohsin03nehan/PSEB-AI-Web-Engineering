# Average of any number of marks (*args)

def average(*marks):
    if len(marks) == 0:
        return 0

    total = sum(marks)
    return total / len(marks)


print(average(80, 90, 70))

print(average())