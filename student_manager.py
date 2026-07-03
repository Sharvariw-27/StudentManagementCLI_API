from json_handler import save_students, load_students


students = load_students("students.json")


def add_student():
    student = {}

    student["id"] = input("Enter Student ID: ")
    student["name"] = input("Enter Name: ")
    student["age"] = input("Enter Age: ")
    student["course"] = input("Enter Course: ")

    students.append(student)

    print("\nStudent added successfully!\n")


def view_students():

    if len(students) == 0:
        print("\nNo students found.\n")
        return

    print("\n------ Student List ------")

    for student in students:
        print(f"ID     : {student['id']}")
        print(f"Name   : {student['name']}")
        print(f"Age    : {student['age']}")
        print(f"Course : {student['course']}")
        print("--------------------------")


def search_student():

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:
            print("\nStudent Found\n")

            print(f"ID     : {student['id']}")
            print(f"Name   : {student['name']}")
            print(f"Age    : {student['age']}")
            print(f"Course : {student['course']}")
            return

    print("\nStudent not found.\n")


def update_student():

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            student["name"] = input("Enter New Name: ")
            student["age"] = input("Enter New Age: ")
            student["course"] = input("Enter New Course: ")

            print("\nStudent updated successfully!\n")
            return

    print("\nStudent not found.\n")


def delete_student():

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            students.remove(student)

            print("\nStudent deleted successfully!\n")
            return

    print("\nStudent not found.\n")


def save_data():
    save_students("students.json", students)
    print("\nData saved successfully!\n")


def load_data():
    global students

    students = load_students("students.json")

    print("\nData loaded successfully!\n")