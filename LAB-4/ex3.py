def max_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c


print(max_of_three(10, 20, 30))
print(max_of_three(5, 15, 10))
print(max_of_three(25, 10, 15))
print(max_of_three(7, 7, 7))