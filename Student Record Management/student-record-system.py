# Student Record Management System using File Handling

FILE_NAME = "students.txt"


# Add Student
def add_student():
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    subject = input("Enter Subject: ")
    marks = input("Enter Marks: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{name},{age},{subject},{marks}\n")

    print("Student added successfully!\n")


# View Students
def view_students():

    try:
        with open(FILE_NAME, "r") as file:
            records = file.readlines()

        if not records:
            print("No student records found!\n")
            return

        print("\n===== Student Records =====")

        for i, record in enumerate(records, start=1):
            name, age, subject, marks = record.strip().split(",")

            print(f"\nStudent {i}")
            print(f"Name: {name}")
            print(f"Age: {age}")
            print(f"Subject: {subject}")
            print(f"Marks: {marks}")

    except FileNotFoundError:
        print("No student records available!\n")


# Search Student
def search_student():

    name_to_search = input("Enter student name to search: ")

    try:
        with open(FILE_NAME, "r") as file:
            records = file.readlines()

        for record in records:
            name, age, subject, marks = record.strip().split(",")

            if name.lower() == name_to_search.lower():

                print("\nStudent Found:")
                print(f"Name: {name}")
                print(f"Age: {age}")
                print(f"Subject: {subject}")
                print(f"Marks: {marks}")
                return

        print("Student not found!\n")

    except FileNotFoundError:
        print("No student records available!\n")


# Update Student
def update_student():

    name_to_update = input("Enter student name to update: ")

    try:
        with open(FILE_NAME, "r") as file:
            records = file.readlines()

        updated_records = []
        found = False

        for record in records:

            name, age, subject, marks = record.strip().split(",")

            if name.lower() == name_to_update.lower():

                new_name = input("Enter New Name: ")
                new_age = input("Enter New Age: ")
                new_subject = input("Enter New Subject: ")
                new_marks = input("Enter New Marks: ")

                updated_records.append(
                    f"{new_name},{new_age},{new_subject},{new_marks}\n"
                )

                found = True

            else:
                updated_records.append(record)

        with open(FILE_NAME, "w") as file:
            file.writelines(updated_records)

        if found:
            print("Student record updated successfully!\n")
        else:
            print("Student not found!\n")

    except FileNotFoundError:
        print("No student records available!\n")


# Delete Student
def delete_student():

    name_to_delete = input("Enter student name to delete: ")

    try:
        with open(FILE_NAME, "r") as file:
            records = file.readlines()

        updated_records = []
        found = False

        for record in records:

            name, age, subject, marks = record.strip().split(",")

            if name.lower() == name_to_delete.lower():
                found = True

            else:
                updated_records.append(record)

        with open(FILE_NAME, "w") as file:
            file.writelines(updated_records)

        if found:
            print("Student deleted successfully!\n")
        else:
            print("Student not found!\n")

    except FileNotFoundError:
        print("No student records available!\n")


# Main Menu
while True:

    print("===== Student Record Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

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
        print("Exiting Program...")
        break

    else:
        print("Invalid choice! Please try again.\n")