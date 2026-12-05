# Name: Paul Vincent M. Pavo
# Section: IV-BSIT-B
# Activity: P7 - Student Management System with Classes
# Date: December 5, 2026


class Subject:
    # Represents a subject offered by the school.

    def __init__(self, code, name):
        self.code = code
        self.name = name

    def display(self):
        return f"{self.code} - {self.name}"


class Student:
    # Stores student information and protects the student's grade.

    def __init__(self, student_id, name, course_section, grade):
        self.student_id = student_id
        self.name = name
        self.course_section = course_section
        self.__grade = None
        self.subjects = []
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, new_grade):
        if not isinstance(new_grade, (int, float)) or isinstance(new_grade, bool):
            raise ValueError("Grade must be a number.")
        if not 0 <= new_grade <= 100:
            raise ValueError("Grade must be from 0 to 100.")
        self.__grade = float(new_grade)

    def update_information(self, name=None, course_section=None):
        if name:
            self.name = name
        if course_section:
            self.course_section = course_section

    def enroll_subject(self, subject):
        if subject not in self.subjects:
            self.subjects.append(subject)

    def display_information(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Course/Section: {self.course_section}")
        print(f"General Average: {self.get_grade():.2f}")
        if self.subjects:
            print("Enrolled Subjects:")
            for subject in self.subjects:
                print(f"  - {subject.display()}")


class Section:
    # Groups student objects under one section.

    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print(f"\n===== STUDENTS IN {self.section_name} =====")
        if not self.students:
            print("\nNo students in this section.")
            return

        for number, student in enumerate(self.students, start=1):
            print(f"\nStudent {number}")
            student.display_information()


def main():
    python = Subject("ELEC4", "Python Programming")
    nodejs = Subject("ELEC3", "Node.js")

    student_one = Student("23-LN-8000", "Ron Weasley", "IV-BSIT-B", 95.25)
    student_two = Student("23-LN-8080", "Zoro Roronoa", "IV-BSIT-A", 97.00)
    student_three = Student("23-LN-1111", "Rock Lee", "IV-BSIT-B", 98.00)

    student_one.enroll_subject(python)
    student_one.enroll_subject(nodejs)
    student_two.enroll_subject(python)
    student_three.enroll_subject(nodejs)

    section = Section("IV-BSIT-B")
    section.add_student(student_one)
    section.add_student(student_two)
    section.add_student(student_three)

    print("===== UPDATE STUDENT INFORMATION =====")
    print("\nBefore update:")
    print(f"  Name: {student_two.name}")
    print(f"  Course/Section: {student_two.course_section}")
    print(f"  Grade: {student_two.get_grade():.2f}")

    student_two.update_information(name="Roronoa Zoro", course_section="IV-BSIT-B")
    student_two.set_grade(99.4)

    print("\nAfter update:")
    print(f"  Name: {student_two.name}")
    print(f"  Course/Section: {student_two.course_section}")
    print(f"  Grade: {student_two.get_grade():.2f}")

    print("\n===== PRIVATE GRADE VALIDATION TEST =====")
    new_grade = 105
    print(f"\nTrying to set {student_three.name}'s grade to {new_grade}...")
    print(f"Current grade: {student_three.get_grade():.2f}")
    try:
        student_three.set_grade(new_grade)
    except ValueError as error:
        print(f"Update rejected: {error}")
    print(f"Grade after attempt: {student_three.get_grade():.2f}")

    section.list_students()


if __name__ == "__main__":
    main()
