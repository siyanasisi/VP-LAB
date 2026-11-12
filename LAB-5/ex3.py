from abc import ABC, abstractmethod


class Animal(ABC):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def make_sound(self):
        pass

    @abstractmethod
    def get_diet_type(self):
        pass


class Lion(Animal):
    def make_sound(self):
        return "Roar!"

    def get_diet_type(self):
        return "Carnivore"


class Penguin(Animal):
    def make_sound(self):
        return "Honk!"

    def get_diet_type(self):
        return "Carnivore"


class Monkey(Animal):
    def make_sound(self):
        return "Ooh ooh!"

    def get_diet_type(self):
        return "Omnivore"


class Zoo:
    def __init__(self):
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)

    def show_zoo_info(self):
        for animal in self.animals:
            print("name:", animal.name)
            print(" age:", animal.age)
            print("sound:", animal.make_sound())
            print("diet :", animal.get_diet_type())
            print()


zoo = Zoo()

zoo.add_animal(Lion("Simba", 5))
zoo.add_animal(Penguin("Pingu", 3))
zoo.add_animal(Monkey("George", 4))

zoo.show_zoo_info()
