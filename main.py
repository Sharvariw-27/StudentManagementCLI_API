from student_manager import *

while True:

    print("=" * 35)
    print(" STUDENT MANAGEMENT SYSTEM")
    print("=" * 35)

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Save Students")
    print("7. Load Students")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        save_data()

    elif choice == "7":
        load_data()

    elif choice == "8":

        save = input("\nDo you want to save before exiting? (y/n): ")

        if save.lower() == "y":
            save_data()

        print("\nThank you for using Student Management System!")

        break

    else:
        print("\nInvalid Choice!\n")