class Student:
    def __init__ (self, student_id, name, department, is_enrolled):
        self.student_id = student_id
        self.name = name
        self.department = department
        self.is_enrolled = is_enrolled

    def display_info (self):
        print ("Student ID : ", self.student_id)
        print ("Name : ", self.name)
        print ("Department : ", self.department)
        print ("Enrolled : ", self.is_enrolled)

s1 = Student (101, "ARAFAT HOSEN EMON","CSE",True)
s2 = Student (102, "Rahim Chodori", "BBA",False)

s1.display_info()
print ("-------------------")
s2.display_info ()
