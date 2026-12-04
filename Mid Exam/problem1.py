class Student :
    def __init__(self, name, age):
        self.name = name
        self.age = age

class StudentDatabase:
    student_list = []

    @classmethod
    def add_student (cls, student):
        cls.student_list.append (student)

s1 = Student ("ARAFAT",20)
s2 = Student ("Emon",21)
s3 = Student ("Rahim",21)

StudentDatabase.add_student (s1)
StudentDatabase.add_student (s2)
StudentDatabase.add_student (s3)

for student in StudentDatabase.student_list:
    print (student.name, student.age)

    
