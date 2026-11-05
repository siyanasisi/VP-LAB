def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

def fahrenheit_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5/9
    return celsius

print("30 градуса по Целзий са равни на", celsius_to_fahrenheit(30), "градуса по Фаренхайт")
print("86 градуса по Фаренхайт са равни на", fahrenheit_to_celsius(86), "градуса по Целзий")