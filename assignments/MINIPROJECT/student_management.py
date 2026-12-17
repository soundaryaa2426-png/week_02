import csv
import os

filename = "students.csv"

if not os.path.exists(filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Roll Number", "Marks"])


def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = input("Enter marks: ")

    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, roll, marks])

    print("Student added successfully")


def display_students():
    with open(filename, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)


def search_student():
    roll = input("Enter roll number to search: ")

    with open(filename, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if len(row) > 1 and row[1] == roll:
                print("Student found:", row)
                return

    print("Student not found")


def delete_student():
    roll = input("Enter roll number to delete: ")
    rows = []

    with open(filename, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        for row in rows:
            if len(row) < 2 or row[1] != roll:
                writer.writerow(row)

    print("Delete operation completed")


while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Thank you")
        break
    else:
        print("Invalid choice")