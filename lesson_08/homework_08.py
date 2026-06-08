class Student:
    def __init__(self, first_name, last_name, age, average_grade):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.average_grade = average_grade

    def change_average_grade(self, new_grade):
        self.average_grade = new_grade

    def show_info(self):
        print("First name:", self.first_name)
        print("Last name:", self.last_name)
        print("Age:", self.age)
        print("Average grade:", self.average_grade)


student = Student("Random", "Student", 30, 85)

student.show_info()

student.change_average_grade(95)

print("After the change of the middle grade:")

student.show_info()