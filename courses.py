courses = ["Math", "Science", "English", "History"]

print("Available Courses:")
for c in courses:
    print("-", c)

new_course = "Computer Basics"
courses.append(new_course)
print("Added course:", new_course)
