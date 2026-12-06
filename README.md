# ELEC4 – Python Self-Paced Assignments

**Name:** Paul Vincent M. Pavo  
**Section:** IV-BSIT-B  
**Subject:** ELEC4 – Python Programming

---

## About This Repository

This repository contains my outputs for the ELEC4 Python Self-Paced Assignments. It includes activities and exercises that demonstrate my understanding of Python fundamentals, functions, modules, data structures, exception handling, file handling, recursion, and object-oriented programming.

Each activity is organized into its own folder, with its source code and screenshots of the program outputs.

## Activities

| Activity | Description | Folder |
|---|---|---|
| P1 – Student Grade Calculator | Calculates the average, highest, and lowest grades and determines the student's passing status. | [p1](set1/p1/) |
| P2 – Custom Module: student_utils | Uses custom modules and Python's built-in datetime module to generate a student grade report. | [p2](set1/p2/) |
| P3 – Student Record Manager | Adds, removes, searches, and displays student records using lists and sets. | [p3](set1/p3/) |
| P4 – Safe Menu Program | Demonstrates exception handling when performing division and reading files. | [p4](set1/p4/) |
| P5 – Student Information File System | Adds, displays, searches, and updates student records using file handling. | [p5](set2/p5/) |
| P6 – Recursion Toolkit | Demonstrates recursive factorial, Fibonacci, summation, and list searching functions. | [p6](set2/p6/) |
| P7 – Student Management System with Classes | Uses classes and objects to manage students, subjects, sections, and grades. | [p7](set2/p7/) |
| P8 – Inheritance and Polymorphism | Demonstrates inheritance, method overriding, and polymorphism using Person, Student, and Teacher classes. | [p8](set2/p8/) |

---

# Set 1 Activities

### P1 – Student Grade Calculator

This activity demonstrates the use of functions, lists, loops, conditional statements, and global and local variables. The program allows users to enter grades and view the average, highest grade, lowest grade, and passing status.

**Run the program:**

```bash
cd set1/p1
python p1_grade_calculator.py
```

**Screenshots:**

**Grade Calculator Output**

![P1 Screenshot](set1/p1/screenshots/P1_Screenshot.png)

**Exit Output**

![P1 Screenshot 2](set1/p1/screenshots/P1_Screenshot_1.png)

---

### P2 – Custom Module

This activity shows how to create and use custom Python modules. In the program I used a separate `student_utils.py` file containing functions for calculating the average, checking the passing status, and getting the highest and lowest grades. I also used the built-in `datetime` module to display the date and time when the report is generated.

**Run the program:**

```bash
cd set1/p2
python p2_main.py
```

**Screenshots:**

**Student Grade Report**

![P2 Program Output](set1/p2/screenshots/program-output.png)

---

### P3 – Record Manager

This activity shows the use of lists and sets to manage student records. The program allows users to add, remove, search, and display student names. It also prevents duplicate entries and supports searching for matching names.

**Run the program:**

```bash
cd set1/p3
python p3_record_manager.py
```

**Screenshots:**

**Add Student**

![Add Student](set1/p3/screenshots/add-student.png)

**Duplicate and Invalid Prevention**

![Duplicate Prevention](set1/p3/screenshots/duplicate-prevention.png)

**Remove Student**

![Remove Student](set1/p3/screenshots/remove-student.png)

**Search Student**

![Search Student](set1/p3/screenshots/search-student.png)

**Display Students**

![Display Students](set1/p3/screenshots/display-students.png)

**Exit Program**

![Exit](set1/p3/screenshots/exit.png)

---

### P4 – Safe Menu Program

This activity shows exception handling using `try`, `except`, `else`, and `finally` blocks. The program provides a menu for dividing two numbers and opening and reading a file. It handles invalid numeric inputs, division by zero, missing files, and invalid menu choices.

**Run the program:**

```bash
cd set1/p4
python p4_exceptions.py
```

**Screenshots:**

**Division by Zero**

![Division by Zero](set1/p4/screenshots/division-by-zero.png)

**Invalid Menu Choice**

![Invalid Menu Choice](set1/p4/screenshots/invalid-menu-choice.png)

**Invalid Value**

![Invalid Value](set1/p4/screenshots/invalid-value.png)

**Missing File**

![Missing File](set1/p4/screenshots/missing-file.png)

---

# Set 2 Activities

### P5 – Student Information File System

This activity demonstrates file input and output in Python. The program allows users to add student records, display all saved records, search for a student using their ID, and update existing student information. It uses a text file named `students.txt` to store records so that the information remains available even after closing and reopening the program.

**Run the program:**

```bash
cd set2/p5
python p5_file_system.py
```

**Screenshots:**

**Record Saved**

![P5 Record Saved](set2/p5/screenshots/p5-record-saved%201.png)

**Record Saved – Additional Example**

![P5 Record Saved 2](set2/p5/screenshots/p5-record-saved%202.png)

**Search Student**

![P5 Search](set2/p5/screenshots/p5-search.png)

**Update Student**

![P5 Update](set2/p5/screenshots/p5-update.png)

**Program Closed and Reopened**

![P5 Closed and Reopened](set2/p5/screenshots/p5-program-closed-and-reopened.png)

**Program Closed and Reopened – Additional Example**

![P5 Closed and Reopened 2](set2/p5/screenshots/p5-program-closed-and-reopened%202.png)

---

### P6 – Recursion Toolkit

This activity demonstrates recursion through different mathematical and list-processing operations. The program includes recursive functions for calculating factorials, generating Fibonacci numbers, finding the sum of numbers, and searching for a value in a list. The search function also supports case-insensitive matching.

**Run the program:**

```bash
cd set2/p6
python p6_recursion.py
```

**Screenshots:**

**Factorial**

![P6 Factorial](set2/p6/screenshots/p6-factorial.png)

**Fibonacci**

![P6 Fibonacci](set2/p6/screenshots/p6-fibonacci.png)

**Recursive Search**

![P6 Search](set2/p6/screenshots/p6-search.png)

**Sum of Numbers**

![P6 Sum](set2/p6/screenshots/p6-sum.png)

---

### P7 – Student Management System with Classes

This activity demonstrates object-oriented programming using classes and objects. The program defines `Subject`, `Student`, and `Section` classes to organize student information. It also demonstrates encapsulation through a private grade attribute, getter and setter methods, and grade validation.

**Run the program:**

```bash
cd set2/p7
python p7_classes.py
```

**Screenshot:**

**Student Management System Output**

![P7 Output](set2/p7/screenshots/p7-output.png)

---

### P8 – Inheritance and Polymorphism

This activity demonstrates inheritance and polymorphism using a parent class named `Person` and two child classes named `Student` and `Teacher`. The child classes inherit common attributes from the parent class using `super()`. They also override the `introduce()` method to provide their own introductions. Polymorphism is demonstrated by calling the same method on different objects.

**Run the program:**

```bash
cd set2/p8
python p8_inheritance.py
```

**Screenshot:**

**Inheritance and Polymorphism Output**

![P8 Output](set2/p8/screenshots/p8-output.png)

---

## Repository Structure

```text
ELEC4-Python-Pavo/
│
├── .gitignore
├── README.md
│
├── set1/
│   ├── p1/
│   │   ├── p1_grade_calculator.py
│   │   └── screenshots/
│   │       ├── P1_Screenshot.png
│   │       └── P1_Screenshot_1.png
│   │
│   ├── p2/
│   │   ├── p2_main.py
│   │   ├── student_utils.py
│   │   └── screenshots/
│   │       └── program-output.png
│   │
│   ├── p3/
│   │   ├── p3_record_manager.py
│   │   └── screenshots/
│   │       ├── add-student.png
│   │       ├── display-students.png
│   │       ├── duplicate-prevention.png
│   │       ├── exit.png
│   │       ├── remove-student.png
│   │       └── search-student.png
│   │
│   └── p4/
│       ├── p4_exceptions.py
│       └── screenshots/
│           ├── division-by-zero.png
│           ├── invalid-menu-choice.png
│           ├── invalid-value.png
│           └── missing-file.png
│
└── set2/
    ├── p5/
    │   ├── p5_file_system.py
    │   ├── students.txt
    │   └── screenshots/
    │       ├── p5-program-closed-and-reopened 2.png
    │       ├── p5-program-closed-and-reopened.png
    │       ├── p5-record-saved 1.png
    │       ├── p5-record-saved 2.png
    │       ├── p5-search.png
    │       └── p5-update.png
    │
    ├── p6/
    │   ├── p6_recursion.py
    │   └── screenshots/
    │       ├── p6-factorial.png
    │       ├── p6-fibonacci.png
    │       ├── p6-search.png
    │       └── p6-sum.png
    │
    ├── p7/
    │   ├── p7_classes.py
    │   └── screenshots/
    │       └── p7-output.png
    │
    └── p8/
        ├── p8_inheritance.py
        └── screenshots/
            └── p8-output.png
```

---

## Technologies and Concepts Used

- **Python** – Programming language used for the activities.
- **Functions** – Used to organize program operations into reusable blocks of code.
- **Lists** – Used to store and manage collections of data.
- **Sets** – Used to store unique values and prevent duplicate student names.
- **Modules** – Used to organize and reuse Python functions across files.
- **datetime** – Built-in module used to retrieve and format the current date and time.
- **Exception Handling** – Used to handle errors through `try`, `except`, `else`, and `finally` blocks.
- **File Handling** – Used to read, write, and save student records in text files.
- **Recursion** – Used to solve problems by having functions call themselves.
- **Object-Oriented Programming** – Used to organize programs through classes and objects.
- **Encapsulation** – Used to protect and validate student grade information.
- **Inheritance** – Used to create child classes that inherit attributes and methods from a parent class.
- **Polymorphism** – Demonstrated by overriding methods and using the same method name for different object behaviors.

---

## How to Run

1. Install Python on your computer.
2. Clone or download this repository.
3. Open the project folder in your terminal or code editor.
4. Navigate to the folder of the activity you want to run.
5. Execute the corresponding Python file using the `python` command.

Example:

```bash
cd set2/p5
python p5_file_system.py
```

---

## GitHub Repository

**Repository Link:**  
[ELEC4-Python-Pavo](https://github.com/paulvincent-p/ELEC4-Python-Pavo)

**Branches:**

- `main` – Main branch that contains the completed and merged assignment sets.
- `set-1` – Branch that contains the Set 1 activities.
- `set-2` – Branch that contains the Set 2 activities.
