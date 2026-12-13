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
        self.assertEqual(self.test_student.student_id, '12345')

    def test_invalid_student_id(self):
        with self.assertRaises(ValueError) as ex:
            self.test_student.student_id = '123'
        self.assertEqual("Student ID must be at least 4 digits long!", str(ex.exception))

    def test_student_id_strip(self):
        self.test_student.student_id = ' 1234 '
        self.assertEqual(self.test_student.student_id, '1234')

    def test_student_id_short_and_strip(self):
        with self.assertRaises(ValueError) as ex:
            self.test_student.student_id = ' 12 '
        self.assertEqual('Student ID must be at least 4 digits long!', str(ex.exception))

    def test_valid_name(self):
        self.assertEqual(self.test_student.name, 'Sasho')

    def test_invalid_name(self):
        with self.assertRaises(ValueError) as ex:
            self.test_student.name = ''
        self.assertEqual('Student name cannot be null or empty!', str(ex.exception))

    def test_two_names_len(self):
        self.test_student.name = 'Alex Rangelov'
        self.assertEqual(self.test_student.name, 'Alex Rangelov')

    def test_name_with_multiple_spaces(self):
        with self.assertRaises(ValueError) as ex:
            self.test_student.name = '    '
        self.assertEqual('Student name cannot be null or empty!', str(ex.exception))

    def test_name_with_multiple_internal_spaces(self):
        self.test_student.name = 'Alex   Rangelov'
        self.assertEqual(self.test_student.name, 'Alex   Rangelov')

    def test_great_valid_student_gpa(self):
        self.assertEqual(self.test_student.student_gpa, 5.50)

    def test_equal_student_gpa(self):
        with self.assertRaises(ValueError) as ex:
            self.test_student.student_gpa = 1.0
        self.assertEqual('Student GPA must be more than 1.0!', str(ex.exception))

    def test_less_student_gpa(self):
        with self.assertRaises(ValueError) as ex:
            self.test_student.student_gpa = 0.5
        self.assertEqual('Student GPA must be more than 1.0!', str(ex.exception))

    def test_valid_student_gpa_with_very_small_difference(self):
        self.test_student.student_gpa = 1.00001
        self.assertEqual(self.test_student.student_gpa, 1.00001)

    def test_invalid_student_gpa_with_very_small_difference(self):
        with self.assertRaises(ValueError) as ex:
            self.test_student.student_gpa = 0.99999
        self.assertEqual('Student GPA must be more than 1.0!', str(ex.exception))


    def test_apply_to_college_valid_gpa_and_collage_with_small_letters(self):
        result = self.test_student.apply_to_college(5.00, 'bfu')

        self.assertEqual(result, 'Sasho successfully applied to bfu.')
        self.assertIn('BFU', self.test_student.colleges)

    def test_apply_to_college_valid_gpa_and_collage_with_big_letters(self):
        result = self.test_student.apply_to_college(5.00, 'BFU')

        self.assertEqual(result, 'Sasho successfully applied to BFU.')
        self.assertIn('BFU', self.test_student.colleges)

    def test_apply_to_college_invalid_gpa(self):
        result = self.test_student.apply_to_college(6.00, 'bfu')

        self.assertEqual(result, 'Application failed!')
        self.assertNotIn('BFU', self.test_student.colleges)

    def test_apply_to_college_gpa_required_equal_to_gpa_student(self):
        result = self.test_student.apply_to_college(5.50, 'BFU')
        self.assertEqual(result, 'Sasho successfully applied to BFU.')
        self.assertIn('BFU', self.test_student.colleges)

    def test_apply_to_college_add_same_colleges(self):
        self.test_student.apply_to_college(5.50, 'BFU')
        self.test_student.apply_to_college(5.50, 'bfu')

        self.assertEqual(self.test_student.colleges, {'BFU'})

    def test_apply_to_college_apply_two_colleges(self):
        result = self.test_student.apply_to_college(5.50, 'BFU')
        self.assertEqual(result, 'Sasho successfully applied to BFU.')
        result = self.test_student.apply_to_college(5.50, 'SU')
        self.assertEqual(result, 'Sasho successfully applied to SU.')
        self.assertIn('BFU', self.test_student.colleges)
        self.assertIn('SU', self.test_student.colleges)

    def test_update_valid_gpa(self):
        result = self.test_student.update_gpa(3.00)

        self.assertEqual(result, 'Student GPA was successfully updated.')
        self.assertEqual(self.test_student.student_gpa, 3.00)

    def test_update_invalid_gpa(self):
        result = self.test_student.update_gpa(0.5)

        self.assertEqual(result, 'The GPA has not been changed!')
        self.assertEqual(self.test_student.student_gpa, 5.50)

    def test_update_gpa_equal_boundary(self):
        result = self.test_student.update_gpa(1.0)

        self.assertEqual(result, 'The GPA has not been changed!')
        self.assertEqual(self.test_student.student_gpa, 5.50)

    def test_update_gpa_boundary(self):
        result = self.test_student.update_gpa(1.01)

        self.assertEqual(result, 'Student GPA was successfully updated.')
        self.assertEqual(self.test_student.student_gpa, 1.01)

    def test_update_gpa_no_change(self):
        result = self.test_student.update_gpa(5.50)

        self.assertEqual(result, 'Student GPA was successfully updated.')
        self.assertEqual(self.test_student.student_gpa, 5.50)

    def test_equal_students(self):
        second_student = SeniorStudent('54321', 'Ivan', 5.50)
        self.assertEqual(self.test_student, second_student)

    def test_not_equal_students(self):
        second_student = SeniorStudent('54321', 'Ivan', 4.50)
        self.assertNotEqual(self.test_student, second_student)

    def test_not_equal_students_with_higher_gpa(self):
        second_student = SeniorStudent('54321', 'Ivan', 5.75)

        self.assertNotEqual(self.test_student, second_student)


if __name__ == "__main__":
    main()