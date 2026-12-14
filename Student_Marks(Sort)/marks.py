class Student:
    def __init__(self, rollno, name, marks):
        self.rollno = rollno
        self.name = name
        self.marks = marks

    def display(self):
        print(self.rollno, self.name, self.marks)


students = []

n = int(input("Enter number of students: "))

for i in range(n):
    rollno = int(input("Enter roll no: "))
    name = input("Enter name: ")
    marks = int(input("Enter marks: "))

    s = Student(rollno, name, marks)
    students.append(s)

# Arrange according to marks (without sort)
for i in range(len(students)):
    for j in range(i + 1, len(students)):
        if students[i].marks < students[j].marks:
            students[i], students[j] = students[j], students[i]

# Store in file
try:
    with open("students.txt", "w") as f:
        for s in students:
            f.write(f"{s.rollno} {s.name} {s.marks}\n")

    print("\nStudents arranged according to marks:")
    for s in students:
        s.display()

    print("student stored successfullyyy")

except Exception as e:
    print("Error:", e)
