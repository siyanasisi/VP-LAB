import math 

try:
    n = int(input("enter positive number: "))

    if n <= 0:
        raise ValueError
    else:
        print(math.sqrt(n))


except ValueError:
    print("invalid num")

finally:
    print("good bye")