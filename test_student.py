
from student import Student

def test_student():
    s = Student("Rahul", "101", "MIT", "Mangalore")

    assert s.name == "Rahul"
    assert s.usn == "101"
    assert s.college == "MIT"
    assert s.city == "Mangalore"
