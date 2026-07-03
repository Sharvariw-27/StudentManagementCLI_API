import json


def save_students(filename, students):
    with open(filename, "w") as file:
        json.dump(students, file, indent=4)


def load_students(filename):
    try:
        with open(filename, "r") as file:
            students = json.load(file)
            return students
    except FileNotFoundError:
        return []