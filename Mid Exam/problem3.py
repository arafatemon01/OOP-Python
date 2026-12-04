class Student:
    def __init__(self, student_id,name, department, is_enrolled):
        self.student_id = student_id
        self.name = name
        self.department = department
        self.is_enrolled = is_enrolled

class StudentDatabase :
    student_list = []

    @classmethod
    def add_student (cls, student):
        cls.student_list.append (student)

s1 = Student (101, "Arafat", "CSE", True)
s2 = Student (102, 'Emon', 'EEE', False)
s3 = Student (103, 'Rahim', 'BBA', True)

StudentDatabase.add_student (s1)
StudentDatabase.add_student (s2)
StudentDatabase.add_student (s3)

for student in StudentDatabase.student_list:
    print("Student ID:", student.student_id)
    print("Name:", student.name)
    print("Department:", student.department)
    print("Enrolled:", student.is_enrolled)
    print("---------------------")