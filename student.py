
class Student:
    def __init__(self, name, usn, college, city):
        self.name = name
        self.usn = usn
        self.college = college
        self.city = city

student = Student(
    input("Enter Name: "),
    input("Enter USN: "),
    input("Enter College: "),
    input("Enter City: ")
)

print("Student Details")
print("Name:", student.name)
print("USN:", student.usn)
print("College:", student.college)
print("City:", student.city)
