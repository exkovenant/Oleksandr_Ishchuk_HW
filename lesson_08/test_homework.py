# test Task 1
from lesson_08.homework import Student, word_count, reverse_string


def test_student_first_name():
    student = Student("Alex", "Smith", 20, 85)
    assert student.first_name == "Alex"

def test_student_last_name():
    student = Student("Alex", "Smith", 20, 85)
    assert student.last_name == "Smith"

def test_student_age():
    student = Student("Alex", "Smith", 20, 85)
    assert student.age == 20

def test_student_change_average_grade():
    student = Student("Alex", "Smith", 20, 85)

    student.change_average_grade(95)

    assert student.average_grade == 95

def test_student_info():
    student = Student("Alex", "Smith", 20, 85)

    assert student.get_student_info() == "Alex Smith, 20, average grade: 85"

# test Task 2
def test_word_count_two_words():
    assert word_count("Hello world") == 2

def test_word_count_many_words():
    assert word_count("Python is very interesting") == 4

def test_word_count_empty_string():
    assert word_count("") == 0

# test Task 3
def test_reverse_string_simple_word():
    assert reverse_string("hello") == "olleh"


def test_reverse_string_with_spaces():
    assert reverse_string("hello world") == "dlrow olleh"


def test_reverse_string_empty_string():
    assert reverse_string("") == ""