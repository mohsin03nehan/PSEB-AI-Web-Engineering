# Mobile phone class


class Mobile:
    def __init__ (self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def show(self):
        print(f"{self.brand} {self.model}: Rs. {self.price}")

Mobile1 = Mobile("Samsung", "A15", 45000)
Mobile2 = Mobile("Apple", "iphone14", 80000)
Mobile3 = Mobile("Vivo", "V25", 50000)

Mobile1.show()
Mobile2.show()
Mobile3.show()