student = {}


def add_student(name, marks):
    student[name] = marks
    print(f"{name} is added with grade {marks}")


def update_student(name, marks):
    if name in student:
        student[name] = marks
        print(f"{name}'s marks are updated now they're: {marks}")

    else:
        print(f"{name} isn't in the list!")


def delete_student(name):
    if name in student:
        del student[name]
        print(f"{name} is deleted.")
    else:
        print(f"{name} isn't in the list.")


def view_all_student():
    if student:
        for name, marks in student.items():
            print(f"{name}:{marks}")
    else:
        print("No student found!")


def main():
    while True:
        print("\n******STUDENT MARKS MANAGEMENT SYSTEM******\n")
        print("1. Add student")
        print("\n2. Update student")
        print("\n3. Delete student")
        print("\n4. View student")
        print("\n5. Exit student")

        choice = int(input("Enter your choice: "))
        if choice == 1:
            name = input("Enter student's name: ")
            marks = int(input("Enter student's marks: "))
            add_student(name, marks)

        elif choice == 2:
            name = input("Enter student's name: ")
            marks = int(input("Enter student's marks: "))
            update_student(name, marks)

        elif choice == 3:
            name = input("Enter student's name: ")
            delete_student(name)

        elif choice == 4:
            view_all_student()

        elif choice == 5:
            print("System exit.")
            break

        else:
            print("Wrong entry!")


main()
