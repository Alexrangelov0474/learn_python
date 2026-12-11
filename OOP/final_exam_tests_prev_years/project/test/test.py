from project.senior_student import SeniorStudent
from unittest import TestCase, main

class SeniorStudentTests(TestCase):
    def setUp(self):
        self.test_student = SeniorStudent('12345', 'Sasho', 5.50)

    def test_init(self):
        self.assertEqual(self.test_student.student_id, '12345')
        self.assertEqual(self.test_student.name, 'Sasho')
        self.assertEqual(self.test_student.student_gpa, 5.50)
        self.assertEqual(self.test_student.colleges, set())

    def test_valid_student_id(self):
        self.test_student.student_id = '12345'
        self.assertEqual(self.test_student.student_id, '12345')

    def test_invalid_student_id(self):
        with self.assertRaises(ValueError) as ex:
            self.test_student.student_id = '123'
        self.assertEqual("Student ID must be at least 4 digits long!", str(ex.exception))

    def test_valid_name(self):
        self.test_student.name = 'Sasho'
        self.assertEqual(self.test_student.name, 'Sasho')

    def test_invalid_name(self):
        with self.assertRaises(ValueError) as ex:
            self.test_student.name = ''
        self.assertEqual('Student name cannot be null or empty!', str(ex.exception))



if __name__ == "__main__":
    main()