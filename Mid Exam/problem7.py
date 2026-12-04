class Student:
    def __init__(self, student_id, name, department):
        self.student_id = student_id
        self.name = name
        self.department = department
        self.is_enrolled = True

    def enroll_student (self):
        self.is_enrolled = True
        print ("Student enrolled successfully.")

    def drop_student (self):
        self.is_enrolled = False
        print ("Student dropped successfully!")

    def view_student_info (self):
        print ("Student ID :",self.student_id)
        print ("Name : ",self.name)
        print ("Department: ",self.department)
        print ("Enrollment status: ",self.is_enrolled)

class StudentDatabase:
    student_list = []

    @classmethod
    def add_student (cls, student):
        cls.student_list.append (student)
        print("Student added successfuly")

    @classmethod
    def view_all_students (cls):
        if not cls.student_list:
            print ("No student found!")
        else:
            for student in cls.student_list:
                print("------------------")
                student.view_student_info ()

    @classmethod
    def enroll_student (cls, student_id):
        for student in cls.student_list:
            if student.student_id == student_id:
                student.enroll_student()
                return
    
        print ("Student not found")

    @classmethod
    def drop_student (cls, student_id):
        for student in cls.student_list:
            if student.student_id == student_id:
                student.drop_student ()
                return
        print ("Student not found")

s1 = Student(101, "Arafat", "CSE")
s2 = Student(102, "Rahim", "EEE")

StudentDatabase.add_student (s1)
StudentDatabase.add_student (s2)

    
while True:
    print ("\n ------Student Management System-------")
    print ("1. View All Student")
    print ("2. Enroll Student")
    print ("3. Drop Student")
    print ("4. Exit")

    choice = input ("Enter your choice : ")
    if choice =='1':
        StudentDatabase.view_all_students()
    elif choice =='2':
        student_id = int(input("Enter student ID"))
        StudentDatabase.enroll_student (student_id)
    elif choice == '3':
        student_id = int (input ("Enter student ID: "))
        StudentDatabase.drop_student (student_id)
    elif choice == '4':
        print ("Thank you. Program exited.")
        break
    else:
        print ("Invalid choice! please try again.")