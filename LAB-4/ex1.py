def calculate_discount(price, discount_percent):
    final_price = price - (price * (discount_percent / 100))
    return final_price


print(calculate_discount(100, 20))  
print(calculate_discount(50, 10))
print(calculate_discount(200, 15))