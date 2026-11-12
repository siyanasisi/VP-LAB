class Employee:
    def __init__(self, name, salary, hours_per_week):
        self.name = name
        self.salary = salary
        self.hours_per_week = hours_per_week

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Salary cant be negative")
        self.__salary = value

    @property
    def hours_per_week(self):
        return self.__hours_per_week

    @hours_per_week.setter
    def hours_per_week(self, value):
        if value <1 or value > 68:
            raise ValueError("Hours per week must be between 1 and 68")
        self.__hours_per_week = value


e = Employee("ivan", 50000, 40)

print("name:", e.name)
print("salary:", e.salary)
print("hours per week:", e.hours_per_week)

''' 
try:
    e.salary = -1000
except ValueError as ve:
    print("Error:", ve)

try:
    e.hours_per_week = 70
except ValueError as ve:
    print("Error:", ve)

'''