
from unittest import TestCase, main
from project.star_system import StarSystem


class StarSystemTests(TestCase):
    def setUp(self):
        self.system = StarSystem("Solar System", "Yellow dwarf", "Single", 8, (1, 5))

    def test_init(self):
        self.assertEqual(self.system.name, "Solar System")
        self.assertEqual(self.system.star_type, "Yellow dwarf")
        self.assertEqual(self.system.system_type, "Single")
        self.assertEqual(self.system.num_planets, 8)
        self.assertEqual(self.system.habitable_zone_range, (1, 5))

    def test_init_without_habitable_zone(self):
        system = StarSystem("Mars System", "Red dwarf", "Single", 2)
        self.assertIsNone(system.habitable_zone_range)

    def test_valid_name(self):
        self.system.name = "Mars System"
        self.assertEqual(self.system.name, "Mars System")

    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            self.system.name = ""
        with self.assertRaises(ValueError):
            self.system.name = "   "

    def test_valid_star_type(self):
        for star_type in StarSystem._STAR_TYPES:
            self.system.star_type = star_type
            self.assertEqual(self.system.star_type, star_type)

    def test_invalid_star_type(self):
        with self.assertRaises(ValueError):
            self.system.star_type = "Green star"

    def test_valid_system_type(self):
        for system_type in StarSystem._STAR_SYSTEM_TYPES:
            self.system.system_type = system_type
            self.assertEqual(self.system.system_type, system_type)

    def test_invalid_system_type(self):
        with self.assertRaises(ValueError):
            self.system.system_type = "Double"

    def test_valid_num_planets(self):
        self.system.num_planets = 5
        self.assertEqual(self.system.num_planets, 5)
        self.system.num_planets = 0
        self.assertEqual(self.system.num_planets, 0)

    def test_invalid_num_planets(self):
        with self.assertRaises(ValueError):
            self.system.num_planets = -1

    def test_valid_habitable_zone_range(self):
        self.system.habitable_zone_range = (2, 6)
        self.assertEqual(self.system.habitable_zone_range, (2, 6))
        self.system.habitable_zone_range = None
        self.assertIsNone(self.system.habitable_zone_range)

    def test_invalid_habitable_zone_range(self):
        with self.assertRaises(ValueError):
            self.system.habitable_zone_range = (1, 2, 3)
        with self.assertRaises(ValueError):
            self.system.habitable_zone_range = (5, 2)
        with self.assertRaises(ValueError):
            self.system.habitable_zone_range = (3, 3)

    def test_is_habitable(self):
        self.assertTrue(self.system.is_habitable)
        self.system.habitable_zone_range = None
        self.assertFalse(self.system.is_habitable)
        self.system.habitable_zone_range = (1, 5)
        self.system.num_planets = 0
        self.assertFalse(self.system.is_habitable)

    def test_greater_than(self):
        other = StarSystem("Other System", "Red dwarf", "Binary", 4, (1, 3))
        self.assertTrue(self.system > other)
        other = StarSystem("Other System", "Red dwarf", "Binary", 4, (1, 6))
        self.assertFalse(self.system > other)

    def test_greater_than_equal(self):
        other = StarSystem("Other System", "Red dwarf", "Binary", 4, (1, 5))
        self.assertFalse(self.system > other)

    def test_greater_than_invalid_self(self):
        self.system.habitable_zone_range = None
        other = StarSystem("Other System", "Red dwarf", "Binary", 4, (1, 3))
        with self.assertRaises(ValueError):
            self.system > other

    def test_greater_than_invalid_other(self):
        other = StarSystem("Other System", "Red dwarf", "Binary", 0, None)
        with self.assertRaises(ValueError):
            self.system > other

    def test_compare_star_systems_self_is_wider(self):
        other = StarSystem("Other System", "Red dwarf", "Binary", 4, (1, 3))
        result = StarSystem.compare_star_systems(self.system, other)
        self.assertEqual(result, "Solar System has a wider habitable zone than Other System.")

    def test_compare_star_systems_other_is_wider(self):
        other = StarSystem("Other System", "Red dwarf", "Binary", 4, (1, 6))
        result = StarSystem.compare_star_systems(self.system, other)
        self.assertEqual(result, "Other System has a wider or equal habitable zone compared to Solar System.")

    def test_compare_star_systems_equal(self):
        other = StarSystem("Other System", "Red dwarf", "Binary", 4, (1, 5))
        result = StarSystem.compare_star_systems(self.system, other)
        self.assertEqual(result, "Other System has a wider or equal habitable zone compared to Solar System.")

    def test_compare_star_systems_invalid(self):
        other = StarSystem("Other System", "Red dwarf", "Binary", 0, None)
        result = StarSystem.compare_star_systems(self.system, other)
        self.assertEqual(result, "Comparison not possible: One or both systems lack a defined habitable zone or planets.")

    def test_compare_star_systems_self_invalid(self):
        self.system.habitable_zone_range = None
        other = StarSystem("Other System", "Red dwarf", "Binary", 4, (1, 3))
        result = StarSystem.compare_star_systems(self.system, other)
        self.assertEqual(result, "Comparison not possible: One or both systems lack a defined habitable zone or planets.")


if __name__ == '__main__':
    main()
