# Name: Estifanie Fernando | Section: IV-BSIT B | Activity: P8 | Date: 2026-11-27


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"I am {self.name}, age {self.age}.")


class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def introduce(self):
        print(
            f"Student: {self.name}, age {self.age}, course {self.course}."
        )


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        print(
            f"Teacher: {self.name}, age {self.age}, "
            f"teaches {self.subject}."
        )


def main():
    people = [
        Person("Morgan Lee", 30),
        Student("Estifanie Fernando", 20, "BSIT"),
        Teacher("Carl Gustaf Patrik Ferrer", 35, "Programming"),
    ]
    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()


# Student and Teacher inherit common name and age attributes from Person.
# super().__init__() calls the parent constructor so those attributes are set.
# Each child class overrides introduce() to provide a class-specific message.
# The shared loop demonstrates polymorphism because one method call selects
# different behavior based on each object's actual class.
