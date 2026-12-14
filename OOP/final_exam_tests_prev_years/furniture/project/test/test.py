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

    def test_init_with_default_values(self):
        furniture = Furniture('Chair', 100.0, (80, 120, 60))
        self.assertTrue(furniture.in_stock)
        self.assertIsNone(furniture.weight)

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

    def test_model_with_only_spaces(self):
        with self.assertRaises(ValueError):
            self.test_furniture.model = ' ' * 50

    def test_model_with_numbers_as_string(self):
        self.test_furniture.model = '12345'
        self.assertEqual(self.test_furniture.model, '12345')

    def test_valid_price(self):
        self.assertEqual(self.test_furniture.price, 450.0)

    def test_price_with_small_positive_value(self):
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

    def test_valid_dimensions(self):
        self.assertEqual(self.test_furniture.dimensions, (200, 90, 85))

    def test_dimension_with_two_params(self):
        with self.assertRaises(ValueError) as ex:
            self.test_furniture.dimensions = (200, 30)
        self.assertEqual('Dimensions tuple must contain 3 integers.', str(ex.exception))

    def test_dimension_with_one_params(self):
        with self.assertRaises(ValueError) as ex:
            self.test_furniture.dimensions = (200,)
        self.assertEqual('Dimensions tuple must contain 3 integers.', str(ex.exception))

    def test_dimension_with_more_than_three_params(self):
        with self.assertRaises(ValueError) as ex:
            self.test_furniture.dimensions = (200, 30, 20, 50)
        self.assertEqual('Dimensions tuple must contain 3 integers.', str(ex.exception))

    def test_dimension_with_empty_tuple(self):
        with self.assertRaises(ValueError) as ex:
            self.test_furniture.dimensions = ()
        self.assertEqual('Dimensions tuple must contain 3 integers.', str(ex.exception))

    def test_dimension_with_small_numbers(self):
        self.test_furniture.dimensions = (1, 2, 3)
        self.assertEqual(self.test_furniture.dimensions, (1, 2, 3))

    def test_dimension_with_three_negative_params(self):
        with self.assertRaises(ValueError) as ex:
            self.test_furniture.dimensions = (-200, -30, -20)
        self.assertEqual('Dimensions tuple must contain integers greater than zero.', str(ex.exception))

    def test_dimension_with_negative_param(self):
        with self.assertRaises(ValueError) as ex:
            self.test_furniture.dimensions = (-200, 30, 20)
        self.assertEqual('Dimensions tuple must contain integers greater than zero.', str(ex.exception))

    def test_dimension_with_zero_param(self):
        with self.assertRaises(ValueError) as ex:
            self.test_furniture.dimensions = (200, 0, 20)
        self.assertEqual('Dimensions tuple must contain integers greater than zero.', str(ex.exception))

    def test_dimension_with_one_zero_and_one_negative_params(self):
        with self.assertRaises(ValueError) as ex:
            self.test_furniture.dimensions = (-200, 0, 20)
        self.assertEqual('Dimensions tuple must contain integers greater than zero.', str(ex.exception))

    def test_weight_as_none(self):
        self.test_furniture.weight = None
        self.assertIsNone(self.test_furniture.weight)

    def test_weight_with_big_negative_number(self):
        with self.assertRaises(ValueError) as ex:
            self.test_furniture.weight = -10000
        self.assertEqual('Weight must be greater than zero.', str(ex.exception))

    def test_weight_with_small_negative_float_number(self):
        with self.assertRaises(ValueError) as ex:
            self.test_furniture.weight = -0.1
        self.assertEqual('Weight must be greater than zero.', str(ex.exception))

    def test_weight_with_small_positive_int_number(self):
        self.test_furniture.weight = 1
        self.assertEqual(self.test_furniture.weight, 1)

    def test_weight_with_big_positive_int_number(self):
        self.test_furniture.weight = 10000000
        self.assertEqual(self.test_furniture.weight, 10000000)

    def test_weight_with_small_positive_float_number(self):
        self.test_furniture.weight = 0.1
        self.assertEqual(self.test_furniture.weight, 0.1)

    def test_weight_with_big_positive_float_number(self):
        self.test_furniture.weight = 3123.99393
        self.assertEqual(self.test_furniture.weight, 3123.99393)

    def test_weight_with_zero(self):
        with self.assertRaises(ValueError) as ex:
            self.test_furniture.weight = 0.0
        self.assertEqual('Weight must be greater than zero.', str(ex.exception))

    def test_get_available_status(self):
        status = self.test_furniture.get_available_status()
        self.assertEqual(status, "Model: Sofa is currently in stock.")

    def test_not_in_stock_item_get_available_status(self):
        self.test_furniture.in_stock = False
        status = self.test_furniture.get_available_status()
        self.assertEqual(status, "Model: Sofa is currently unavailable.")

    def test_valid_get_specifications(self):
        status = self.test_furniture.get_specifications()
        self.assertEqual(status, "Model: Sofa has the following dimensions: 200mm x 90mm x 85mm and weighs: 35.5")

    def test_get_specifications_with_none_weight(self):
        self.test_furniture.weight = None
        status = self.test_furniture.get_specifications()
        self.assertEqual(status, "Model: Sofa has the following dimensions: 200mm x 90mm x 85mm and weighs: N/A")



if __name__ == '__main__':
    main()