# Temperature with a setter

'''
Make a class 
Temperature with a private 
set_celsius() and 
__celsius . Add 
get_celsius() ,
to_fahrenheit() . The setter must refuse any value below -273.15
(absolute zero) and keep the old value'''

class Temperature:
    def __init__(self, celsius):
        self.__celsius = None
        self.set_celsius(celsius)

    def set_celsius(self, value):
        if value < -273.15:
            print("Temperature cannot be below absolute zero (-273.15°C).")
        else:
            self.__celsius = value

    def get_celsius(self):
        return self.__celsius

    def to_fahrenheit(self):
        if self.__celsius is not None:
            return (self.__celsius * 9/5) + 32
        else:
            return None

t = Temperature(25)
print(f"Temperature in Celsius: {t.get_celsius()}°C")
t.set_celsius(-300)  # Attempt to set below absolute zero
print(f"Temperature in Celsius after invalid set: {t.get_celsius()}°C")
print(f"Temperature in Fahrenheit: {t.to_fahrenheit()}°F")
