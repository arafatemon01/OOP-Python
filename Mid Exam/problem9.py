class Student:
    def __init__ (self, student_id, name, department):
        self.__student_id = student_id
        self.__name = name
        self.__department = department
        self.__is_enrolled = True
    def enroll_student (self):
        if self.__is_enrolled:
            print ("Error: Student is already enrolled!")
        else:
            self.__is_enrolled = True
            print ("Student enrolled successfully")

    def drop_student (self):
        if not self.__is_enrolled:
            print ("student dropped successfully")
        else:
            self.__is_enrolled = False
            print ("Student dropped successfully")

        def view_student_info (self):
             print("\n----- Student Information -----")
             print("Student ID:", self.__student_id)
             print("Name:", self.__name)
             print("Department:", self.__department)

        if self.__is_enrolled:
            print("Status: Enrolled")
        else:
            print("Status: Dropped")
