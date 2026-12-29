class Student:
    def __init__(self, name, skills):
        self.name = name
        self.skills = skills

s1 = Student("Rahul", ["Python", "HTML"])
s2 = Student("Ananya", ["Java", "SQL"])
s3 = Student("Vikram", ["C++", "CSS"])

students = [s1, s2, s3]

for student in students:
    print("Name:", student.name, "| Skills:", student.skills)
