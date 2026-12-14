from project.furniture import Furniture
from unittest import TestCase, main

class FurnitureTests(TestCase):
    def setUp(self):
        self.test_furniture = Furniture('Sofa',450.00,(200, 90, 85),True,35.5)

    def test_init(self):
        self.assertEqual(self.test_furniture.model, 'Sofa')
        self.assertEqual(self.test_furniture.price, 450.0)
        self.assertEqual(self.test_furniture.dimensions, (200, 90, 85))
        self.assertEqual(self.test_furniture.in_stock, True)
        self.assertEqual(self.test_furniture.weight, 35.5)

    def test_valid_model(self):
        self.assertEqual(self.test_furniture.model, 'Sofa')

    def test_model_with_name_and_spaces(self):
        self.test_furniture.model = '  Sofa  '
        self.assertEqual(self.test_furniture.model, '  Sofa  ')

    def test_empty_string_model(self):
        with self.assertRaises(ValueError) as ex:
            self.test_furniture.model = ''
        self.assertEqual('Model must be a non-empty string with a maximum length of 50 characters.', str(ex.exception))

    def test_model_with_more_than_50_elements(self):
        with self.assertRaises(ValueError) as ex:
            self.test_furniture.model = 'a' * 51
        self.assertEqual('Model must be a non-empty string with a maximum length of 50 characters.', str(ex.exception))

    def test_model_with_exactly_50_elements(self):
        self.test_furniture.model = 'a' * 50
        self.assertEqual(self.test_furniture.model, 'a' * 50)

    def test_model_with_numbers_as_string(self):
        self.test_furniture.model = '12345'
        self.assertEqual(self.test_furniture.model, '12345')

    def test_valid_price(self):
        self.assertEqual(self.test_furniture.price, 450.0)

    def test_with_border_price(self):
        self.test_furniture.price = 0.1
        self.assertEqual(self.test_furniture.price, 0.1)

    def test_with_small_negative_number(self):
        with self.assertRaises(ValueError) as ex:
            self.test_furniture.price = -0.1
        self.assertEqual('Price must be a non-negative number.', str(ex.exception))

    def test_price_with_big_negative_number(self):
        with self.assertRaises(ValueError) as ex:
            self.test_furniture.price = -1230.0
        self.assertEqual('Price must be a non-negative number.', str(ex.exception))

    def test_price_with_zero_(self):
        self.test_furniture.price = 0.0
        self.assertEqual(self.test_furniture.price, 0.0)








if __name__ == '__main__':
    main()