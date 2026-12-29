class Student:
    def __init__(self, name, math, science, english):
        self.name = name
        self.math = math
        self.science = science
        self.english = english

    def get_total(self):
        return self.math + self.science + self.english

    def get_average(self):
        total = self.get_total()
        return total / 3

    def show_details(self):
        print("Name:", self.name)
        print("Math:", self.math, "| Science:", self.science, "| English:", self.english)
        print("Total Marks:", self.get_total())
        print("Average:", self.get_average())
        print("-----------------------------")


class MarksManager:
    def __init__(self):
        self.students = {}

    def add_student(self):
        name = input("Enter student name: ")

        if name in self.students:
            print("Student already exists!")
        else:
            m = float(input("Enter Math marks: "))
            s = float(input("Enter Science marks: "))
            e = float(input("Enter English marks: "))

            student_obj = Student(name, m, s, e)
            self.students[name] = student_obj
            print("Student added successfully!")

    def view_all(self):
        if len(self.students) == 0:
            print("No records found.")
        else:
            print("\n--- All Student Reports ---")
            for student_obj in self.students.values():
                student_obj.show_details()

    def search_student(self):
        name = input("Enter name to search: ")
        student_obj = self.students.get(name)

        if student_obj is not None:
            print("\n--- Student Found ---")
            student_obj.show_details()
        else:
            print("Student not found.")

    def delete_student(self):
        name = input("Enter name to delete: ")

        if name in self.students:
            self.students.pop(name)
            print(name, "has been deleted.")
        else:
            print("Student not found.")


def main():
    manager = MarksManager()

    while True:
        print("\n=== MARKS MANAGER ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.view_all()
        elif choice == "3":
            manager.search_student()
        elif choice == "4":
            manager.delete_student()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")


main()
