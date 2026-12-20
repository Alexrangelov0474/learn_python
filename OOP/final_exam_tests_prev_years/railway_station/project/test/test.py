from unittest import TestCase, main
from collections import deque
from project.railway_station import RailwayStation


class RailwayStationTests(TestCase):
    def setUp(self):
        self.test_station = RailwayStation('Burgas Station')

    def test_init(self):
        self.assertEqual(self.test_station.name, 'Burgas Station')
        self.assertEqual(self.test_station.arrival_trains, deque([]))
        self.assertEqual(self.test_station.departure_trains, deque([]))

    def test_valid_name(self):
        self.test_station.name = 'Sofia Station'
        self.assertEqual(self.test_station.name, 'Sofia Station')

    def test_init_with_invalid_name(self):
        with self.assertRaises(ValueError) as ex:
            RailwayStation('abc')
        self.assertEqual('Name should be more than 3 symbols!', str(ex.exception))

    def test_short_name_error(self):
        with self.assertRaises(ValueError) as ex:
            self.test_station.name = 'ab'
        self.assertEqual('Name should be more than 3 symbols!', str(ex.exception))

    def test_name_with_three_symbols(self):
        with self.assertRaises(ValueError) as ex:
            self.test_station.name = 'abc'
        self.assertEqual('Name should be more than 3 symbols!', str(ex.exception))

    def test_name_only_big_symbols(self):
        self.test_station.name = 'BURGAS STATION'
        self.assertEqual(self.test_station.name, 'BURGAS STATION')

    def test_name_with_exactly_four_digits(self):
        self.test_station.name = '1234'
        self.assertEqual(self.test_station.name, '1234')

if __name__ == '__main__':
    main()
