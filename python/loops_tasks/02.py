''' Long city names
cities = ["Lahore", "Multan", "Karachi", "Quetta", "Peshawar", "Bahawalpur"]
Print only the cities with more than 6 letters'''

cities = ["Lahore", "Multan", "Karachi", "Quetta", "Peshawar", "Bahawalpur"]

for i in cities:
    if len(i) > 6:
        print("City with more than 6 letters :" , i)