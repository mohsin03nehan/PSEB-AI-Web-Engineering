'''Pass or fail list
marks = [78, 45, 92, 33, 67, 88]
Loop through the list and print each mark with Pass (40 or above) or Fail. At the end, print
how many students passed.'''

marks = [78,45,92,33,67,88]
passed_students = 0

for i in marks:
    if i >= 40:
        print(i,"Pass")
        passed_students = passed_students + 1
    else:
        print(i,"Fail")

print("Passed Students: " , passed_students)
    