from project.senior_student import SeniorStudent
from unittest import TestCase, main

class SeniorStudentTests(TestCase):
    def setUp(self):
        self.test_student = SeniorStudent('12345', 'Sasho', 5.50)

    def test_init(self):
        self.assertEqual(self.test_student.student_id, '12345')
        self.assertEqual(self.test_student.name, 'Sasho')
        self.assertEqual(self.test_student.student_gpa, 5.50)



if __name__ == "__main__":
    main()