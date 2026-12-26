from student import Student
from course import Course

if __name__ == "__main__":
    s = Student("Aarav", 101)
    c = Course("CS101", "Intro to Git")
    print(s.info(), "-", c.info())
