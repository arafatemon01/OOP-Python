class Student:
    def __init__(self, student_id, name, department):
        self.student_id = student_id
        self.name = name
        self.department = department
        self.is_enrolled = True

    def view_studentInfo (self):
        print ("Student ID: ", self.student_id)
        print ("Name :",self.name)
        print ("Department : ", self.department)
        print ("Enrollment : ",self.is_enrolled)

s1 = Student (101,'Arafat',"CSE")
s1.view_studentInfo ()