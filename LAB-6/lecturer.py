from person import Person


class Lecturer(Person):
    def __init__(self, name, family, age, nationality, university, experience):
        super().__init__(name, family, age, nationality)
        self.university = university
        self.experience = experience

    def print(self):
        super().print()
        print("Universitet:", self.university)
        print("Prepodavatelski stazh:", self.experience, "godini")


lecturer1 = Lecturer("Petar", "Petrov", 45, "Bulgarian", "TU Sofia", 15)
lecturer2 = Lecturer("Anna", "Ivanova", 38, "Bulgarian", "SU", 10)

lecturer1.print()
print()
lecturer2.print()
                                                                                                                                