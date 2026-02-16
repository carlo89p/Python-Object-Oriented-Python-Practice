import re

class Student:
    def __init__(self, name, email, grades):
        self.name = name
        self.email = email
        self.grades = grades

    def average_grade(self):
        return sum(self.grades) / len(self.grades)
    
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")

    def add_grade(self, grade):
        self.grades.append(grade)

    def grades_tuple(self):
        return tuple(self.grades)


student1 = Student("Jake Smith", "Jake.Smith@gmail.com", [85, 25, 75])
student2 = Student("Betty White", "Betty.w77@gmail.com", [90, 67, 78])
student3 = Student("John Green", "j.green29@hotmail.com", [66, 23, 18])

student1.add_grade(99)
student1.add_grade(78)

student2.add_grade(81)
student2.add_grade(79)

student3.add_grade(39)
student3.add_grade(48)

student1.display_info()
student2.display_info()
student3.display_info()

student_dict = {
    student1.email: student1,
    student2.email: student2,
    student3.email: student3
    }
def get_student_by_email(email):
    return student_dict.get(email, "Student not found")
unique_grades = set(student1.grades + student2.grades + student3.grades) 

print(unique_grades)

try:        
    student1.grades_tuple()[0] = 100
except TypeError:
    print("Cannot modify a tuple, it is immutable.")

student1.grades.pop()
student2.grades.pop()
student3.grades.pop()
print(f"{student1.name} - First Grade: {student1.grades[0]}, Last Grade: {student1.grades[-1]}")
print(f"{student2.name} - First Grade: {student2.grades[0]}, Last Grade: {student2.grades[-1]}")
print(f"{student3.name} - First Grade: {student3.grades[0]}, Last Grade: {student3.grades[-1]}")
print(f"{student1.name} has {len(student1.grades)} grades.")
print(f"{student2.name} has {len(student2.grades)} grades.")
print(f"{student3.name} has {len(student3.grades)} grades.")


email_check = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
for student in [student1, student2, student3]:
    if re.match(email_check, student.email):
        print(f"{student.name} - email valid!")
    else:
        print(f"{student.name} - email invalid!")


good_grade = 0
for student in [student1, student2, student3]:
    for grade in student.grades:
        if grade >= 90:
            good_grade += 1

print(f"Number of grades above 90: {good_grade}")
