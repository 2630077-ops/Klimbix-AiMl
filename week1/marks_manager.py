class MarksManager:
    def __init__(self):
        self.records = {}

    def add_student(self, name, marks):
        self.records[name] = marks
        print("Added", name, "successfully!")

    def average(self, name):
        if name in self.records:
            marks = self.records[name]
            return sum(marks) / len(marks)
        else:
            return None

    def topper(self):
        if len(self.records) == 0:
            return None

        top_name = ""
        highest_avg = -1

        for name in self.records:
            avg = self.average(name)
            if avg > highest_avg:
                highest_avg = avg
                top_name = name

        return top_name

    def save(self, filename="marks.txt"):
        file = open(filename, "w")
        for name in self.records:
            avg = self.average(name)
            file.write(name + ": " + str(avg) + "\n")
        file.close()
        print("Saved all records to", filename)


manager = MarksManager()

while True:
    print("\n1. Add student  2. Show average  3. Show topper  4. Save  5. Exit")
    choice = input("Choose: ")

    try:
        if choice == "1":
            name = input("Enter student name: ")
            marks_input = input("Enter marks separated by spaces: ")
            marks = [float(m) for m in marks_input.split()]
            if len(marks) == 0:
                print("No marks entered!")
            else:
                manager.add_student(name, marks)

        elif choice == "2":
            name = input("Enter student name: ")
            avg = manager.average(name)
            if avg is not None:
                print("Average of", name, "is", avg)
            else:
                print("Student not found!")

        elif choice == "3":
            top_student = manager.topper()
            if top_student is not None:
                print("Topper:", top_student, "with average", manager.average(top_student))
            else:
                print("No records available!")

        elif choice == "4":
            manager.save()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Enter 1 to 5.")

    except ValueError:
        print("Invalid input! Please enter valid numbers for marks.")
