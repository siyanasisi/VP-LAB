from person import Person


class Student(Person):
    def __init__(self, name, family, age, nationality, university, yearofstudy):
        super().__init__(name, family, age, nationality)
        self.university = university
        self.yearofstudy = yearofstudy

    def print(self):
        super().print()
        print("Universitet:", self.university)
        print("Godina na obuchenie:", self.yearofstudy)


student1 = Student("Georgi", "Georgiev", 21, "Bulgarian", "TU Sofia", 2)
student2 = Student("Elena", "Dimitrova", 22, "Bulgarian", "SU", 3)

student1.print()
print()
student2.print()
