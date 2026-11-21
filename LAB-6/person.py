class Person:
    def __init__(self, name, family, age, nationality):
        self.name = name
        self.family = family
        self.age = age
        self.nationality = nationality

    def print(self):
        print("Ime:", self.name)
        print("Familia:", self.family)
        print("Nacionalnost:", self.nationality)


person1 = Person("Ivan", "Ivanov", 20, "Bulgarian")
person2 = Person("Maria", "Petrova", 25, "Bulgarian")

person1.print()
print()
person2.print()
