class Student:
    def __init__(self, student_id, name, department):
        self.student_id = student_id
        self.name = name
        self.department =department
        self.is_enrolled = True

    def enroll_student (self):
        if self.is_enrolled:
            print ("Error : Student is already enrolled!")
        else:
            self.is_enrolled = True
            print ("Student enrolled successfully!")

    def drop_student (self):
        if not self.is_enrolled:
            print ("Error : student is not enrolled!")
        else:
            self.is_enrolled = False
            print ("Student droped successfully")

    def view_student_info (self):
        print("\n -----Student information-----")
        print ("Student ID : ", self.student_id)
        print ("Name : ", self.name)
        print ("Department : ", self.department)

        if self.is_enrolled:
            print ("Status : Enrolled")
        else:
            print ("Status : Dropped")

class StudentDatabase:
    student_list = []

    @classmethod
    def add_student (cls, student):
        cls.student_list.append (student)
        print ("Student added successfully.")

    @classmethod
    def find_student (cls, student_id):
        for student in cls.student_list:
            if student.student_id  == student_id:
                return student

        print ("Error: student not found.")
        return None

    @classmethod
    def enroll_student  (cls, student_id):
        student = cls.find_student (student_id)
        if student is not None:
            student.enroll_student ()

    @classmethod
    def drop_student (cls, student_id):
        student = cls.find_student (student_id)
        if student is not None:
            student.drop_student ()

    @classmethod
    def view_student_info (cls, student_id):
        student = cls.find_student (student_id)
        if student is not None:
            student.view_student_info()

student1 = Student (100,"EMON","CSE")
student2 = Student (101, "Arafat","EEE")

StudentDatabase.add_student(student1)
StudentDatabase.add_student(student2)

StudentDatabase.view_student_info(100)

StudentDatabase.enroll_student(100)
StudentDatabase.drop_student (100)
StudentDatabase.enroll_student (123)
StudentDatabase.view_student_info (101)
    