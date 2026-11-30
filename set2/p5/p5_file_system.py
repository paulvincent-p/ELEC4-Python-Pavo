
# Name: Paul Vincent M. Pavo
# Section: IV-BSIT-B
# Activity: P5 - Student Information File System
# Date: November 30, 2026

FILE_NAME = "students.txt"


def load_students():
    """Load student records from the text file."""
    students = []

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                record = line.strip().split("|")

                if len(record) == 4:
                    student = {
                        "id": record[0],
                        "name": record[1],
                        "course": record[2],
                        "average": record[3]
                    }
                    students.append(student)

    except FileNotFoundError:
        print("\nNo existing student file found. Starting with an empty list.")

    return students


def save_students(students):
    """Save all student records to the text file."""
    with open(FILE_NAME, "w") as file:
        for student in students:
            line = (
                f"{student['id']}|{student['name']}|"
                f"{student['course']}|{student['average']}\n"
            )
            file.write(line)


def add_student(students):
    print("\n===== ADD STUDENT =====\n")

    student_id = input("Enter Student ID: ").strip()

    if any(student["id"] == student_id for student in students):
        print("Error: Student ID already exists.")
        return

    name = input("Enter Full Name: ").strip()
    course = input("Enter Course/Section: ").strip()

    try:
        average = float(input("Enter General Average: "))

        if not 0 <= average <= 100:
            print("\nInvalid average! Enter a value from 0 to 100.")
            return

    except ValueError:
        print("\nInvalid input! The average must be a number.")
        return

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "average": f"{average:.2f}"
    }

    students.append(student)
    save_students(students)

    print("\nStudent record added and saved successfully!")


def display_students(students):
    print("\n===== STUDENT RECORDS =====\n")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print(f"\nStudent ID: {student['id']}")
        print(f"Full Name: {student['name']}")
        print(f"Course/Section: {student['course']}")
        print(f"General Average: {student['average']}")

    print(f"\nTotal Students: {len(students)}")


def search_student(students):
    print("\n===== SEARCH STUDENT =====\n")

    student_id = input("Enter Student ID to search: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("\nStudent record found!")
            print(f"Student ID: {student['id']}")
            print(f"Full Name: {student['name']}")
            print(f"Course/Section: {student['course']}")
            print(f"General Average: {student['average']}")
            return

    print("\nStudent record not found.")


def update_student(students):
    print("\n===== UPDATE STUDENT =====\n")

    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("\nStudent record found!")
            print("Leave a field blank to keep its current value.\n")

            name = input(f"Full Name [{student['name']}]: ").strip()
            course = input(
                f"Course/Section [{student['course']}]: "
            ).strip()
            average_input = input(
                f"General Average [{student['average']}]: "
            ).strip()

            if average_input:
                try:
                    average = float(average_input)

                    if not 0 <= average <= 100:
                        print("\nInvalid average! Update cancelled.")
                        return

                    student["average"] = f"{average:.2f}"

                except ValueError:
                    print("\nInvalid input! Update cancelled.")
                    return

            if name:
                student["name"] = name

            if course:
                student["course"] = course

            save_students(students)
            print("\nStudent record updated successfully!")
            return

    print("\nStudent record not found.")


def display_menu():
    print("\n===== STUDENT INFORMATION SYSTEM =====\n")
    print("[1] Add Student")
    print("[2] Display All Students")
    print("[3] Search Student by ID")
    print("[4] Update Student Information")
    print("[5] Exit")


def main():
    students = load_students()

    while True:
        display_menu()
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            print("\nThank you for using the Student Information System!")
            break

        else:
            print("\nInvalid choice! Please select from 1 to 5.")


if __name__ == "__main__":
    main()
