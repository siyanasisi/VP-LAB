class Product: 
    def __init__(self, name, price, brand): 
        self.name = name 
        self.price = price 
        self.brand = brand

    def get_discouted_price(self, discount_percentage): 
        return self.price - (self.price * discount_percentage / 100)

    def get_info(self):
        print(f"Name: {self.name}, Price: {self.price}, Brand: {self.brand}")

class Clothing(Product):
    def __init__(self, name, price, brand, size, material):
        super().__init__(name, price, brand)
        self.size = size
        self.material = material

    def get_info(self):
        super().get_info()
        print(f"Size: {self.size}, Material: {self.material}")

class Footwear(Product):
    def __init__(self, name, price, brand, eu_size, is_waterproof):
        super().__init__(name, price, brand)
        self.eu_size = eu_size
        self.is_waterproof = is_waterproof

    def get_info(self):
        super().get_info()
        print(f"EU Size: {self.eu_size}, Waterproof: {self.is_waterproof}")


products = [
    Clothing("T-shirt", 20, "Nike", "M", "Cotton"),
    Footwear("Running Shoes", 100, "Adidas", 42, True),
    Clothing("Jeans", 50, "Levi's", "L", "Denim"),
    Footwear("Sandals", 30, "Puma", 40, False)
]

for p in products:
    p.get_info()
    print(f"Discounted Price (10% off): {p.get_discouted_price(10)}\n")