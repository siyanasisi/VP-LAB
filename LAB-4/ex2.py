def is_even(number):
    return number % 2 == 0

print(is_even(4))  
number = [4, 7, 12, 19, 22]

for num in number:
    if is_even(num):
        print(f"{num} e chetno:{is_even(num)}")
    else:
        print(f"{num} e nechetno:{is_even(num)}")