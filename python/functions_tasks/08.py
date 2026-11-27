#  Student profile (**kwargs)

def make_profile(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

    return len(info)


result = make_profile(name="Sara", city="Multan", course="Python")

print("Total details:", result)