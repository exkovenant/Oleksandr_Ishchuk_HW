# Task 1
class Student:
    def __init__(self, first_name, last_name, age, average_grade):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.average_grade = average_grade

    def change_average_grade(self, new_grade):
        self.average_grade = new_grade

    def get_student_info(self):
        return (
            f"{self.first_name} {self.last_name}, "
            f"{self.age}, average grade: {self.average_grade}"
        )

# Task 2
def word_count(text):
    return len(text.split())

# Task 3
def reverse_string(text):
    return text[::-1]
