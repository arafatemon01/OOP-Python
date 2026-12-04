class Student :
    def __init__(self, student_id, name, department, is_enrolled):
        self.student_id = student_id
        self.name = name
        self.department = department
        self.is_enrolled = is_enrolled

    def enroll_student (self):
            if not self.is_enrolled:
                self.is_enrolled = True
                print ("Student enrolled successfully.")
            else:
                print ("Student is already enrolled")

    def drop_student (self):
         self.is_enrolled  = False
         print ("Student droppen successfully")

class StudentDatabase:
    student_list = []

    @classmethod
    def add_student(cls, student):
        cls.student_list.append(student)

s1 = Student(101, "Emon", "CSE", True)
s2 = Student(102, "Arafat", "CSE", True)
s3 = Student(103, "Rahim", "BBA", False)

s3.drop_student ()

for student in StudentDatabase.student_list:
    print(student.student_id, student.name, student.department, student.is_enrolled)