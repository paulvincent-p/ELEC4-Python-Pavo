# Name: Paul Vincent M. Pavo
# Section: IV-BSIT-B
# Activity: P8 - Inheritance and Polymorphism
# Date: December 6, 2026


class Person:
    # Parent class with attributes shared by people.

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"\nHello, my name is {self.name}. I am {self.age} years old. \nIt's LeviOsa not LevioSah~")


class Student(Person):
    # Student inherits the common attributes from Person.

    def __init__(self, name, age, student_id, course_section):
        super().__init__(name, age)
        self.student_id = student_id
        self.course_section = course_section

    def introduce(self):
        print(
            f"\nHi! I am {self.name}, a student in {self.course_section}. "
            f"My student ID is {self.student_id}."
        )


class Teacher(Person):
    # Teacher inherits the common attributes from Person.

    def __init__(self, name, age, subject, department):
        super().__init__(name, age)
        self.subject = subject
        self.department = department

    def introduce(self):
        print(
            f"\nGreetings! I am {self.name}. I teach {self.subject} "
            f"under the {self.department} department.\n"
        )


def main():
    people = [
        Person("Hermione Granger", 30),
        Student("Paul Vincent Pavo", 21, "23-LN-5668", "IV-BSIT-B"),
        Teacher("Severus Snape", 35, "Python Programming", "IT")
    ]

    print("===== INTRODUCTIONS =====")
    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()


# Inheritance is shown because Student and Teacher get the name and age
# from Person using super(), so I didn't have to write them again.
# Each of them also has its own extra details, like student ID or subject.
# Polymorphism is shown because I put all three objects in one list and
# called introduce() on each one. Each object introduces itself in its own way.