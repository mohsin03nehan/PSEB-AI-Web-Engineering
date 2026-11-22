'''. Even multiples of 7
Use a loop to go through the table of 7 (7 to 70) and print only the even results'''

for i in range(1,11):
    result = i * 7 
    if i % 2 == 0:
        print("Only even result from Table of 7 :" , result)

