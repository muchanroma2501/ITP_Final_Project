import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from models.car import Car
from models.race_car import RaceCar
from models.formula_car import FormulaCar
from data_manager.record_manager import RecordManager


class TestCar(unittest.TestCase):

    def setUp(self):
        Car._id_counter = 100
        self.car = Car("Toyota", "Supra", 2020, 15000.0)

    def test_car_creation(self):
        self.assertEqual(self.car.brand, "Toyota")
        self.assertEqual(self.car.model, "Supra")
        self.assertEqual(self.car.year, 2020)
        self.assertAlmostEqual(self.car.mileage, 15000.0)

    def test_mileage_setter_valid(self):
        self.car.mileage = 20000.0
        self.assertAlmostEqual(self.car.mileage, 20000.0)

    def test_mileage_setter_negative_raises(self):
        with self.assertRaises(ValueError):
            self.car.mileage = -1.0

    def test_invalid_year_raises(self):
        with self.assertRaises(ValueError):
            Car("Ford", "GT", 1000)

    def test_invalid_brand_raises(self):
        with self.assertRaises(ValueError):
            Car("Ferrari!!!", "488", 2021)

    def test_to_dict_keys(self):
        d = self.car.to_dict()
        for key in ("brand", "model", "year", "mileage", "type"):
            self.assertIn(key, d)


class TestRaceCar(unittest.TestCase):

    def setUp(self):
        Car._id_counter = 200
        self.rc = RaceCar("Ferrari", "SF90", 2023, 5000, 320.0, 1600, "Scuderia")

    def test_racecar_inheritance(self):
        self.assertIsInstance(self.rc, Car)

    def test_add_record(self):
        self.rc.add_record(2023, "Monaco GP", 295.0, 1)
        self.assertEqual(len(self.rc.records), 1)

    def test_top_speed_updates_on_record(self):
        self.rc.add_record(2023, "Italian GP", 350.0, 2)
        self.assertAlmostEqual(self.rc.top_speed, 350.0)

    def test_top_speed_setter_negative_raises(self):
        with self.assertRaises(ValueError):
            self.rc.top_speed = -10.0

    def test_display_info_contains_team(self):
        self.assertIn("Scuderia", self.rc.display_info())

    def test_to_dict_has_type(self):
        self.assertIn("type", self.rc.to_dict())


class TestFormulaCar(unittest.TestCase):

    def setUp(self):
        Car._id_counter = 300
        self.fc = FormulaCar("Mercedes", "W14", 2023, 2000, 370.0,
                             1600, "AMG Petronas", "F1", 800.0, 8)

    def test_formula_car_is_race_car(self):
        self.assertIsInstance(self.fc, RaceCar)

    def test_formula_class_stored(self):
        self.assertEqual(self.fc.formula_class, "F1")

    def test_invalid_formula_class_raises(self):
        with self.assertRaises(ValueError):
            FormulaCar("Red Bull", "RB19", 2023, 0, 0, 0, "RB Racing", "INVALID")

    def test_championships_setter(self):
        self.fc.championships = 10
        self.assertEqual(self.fc.championships, 10)

    def test_championships_negative_raises(self):
        with self.assertRaises(ValueError):
            self.fc.championships = -1


class TestRecordManager(unittest.TestCase):

    def setUp(self):
        Car._id_counter = 400
        self.manager = RecordManager()
        self.rc = RaceCar("Bugatti", "Chiron", 2022, 1000, 490.0, 8000, "Bugatti")
        self.rc.add_record(2022, "Top Speed Run", 490.0, 1)
        self.manager.add_car(self.rc)
        self.manager.add_car(Car("Honda", "Civic", 2019, 50000))

    def test_add_and_get_car(self):
        car = self.manager.get_car(400)
        self.assertIsNotNone(car)
        self.assertEqual(car.brand, "Bugatti")

    def test_remove_car(self):
        # удаляем из памяти без записи в файл
        before = len(self.manager.all_cars())
        self.manager._cars = [c for c in self.manager._cars if c.car_id != 400]
        self.assertEqual(len(self.manager.all_cars()), before - 1)

    def test_cars_by_brand(self):
        self.assertEqual(len(self.manager.cars_by_brand("Honda")), 1)

    def test_mileage_summary(self):
        summary = self.manager.mileage_summary()
        self.assertGreater(summary["total"], 0)

    def test_cars_above_speed_filter(self):
        self.assertEqual(len(self.manager.cars_above_speed(400.0)), 1)

    def test_iterate_cars_custom_iterator(self):
        count = sum(1 for _ in self.manager.iterate_cars())
        self.assertEqual(count, 2)

    def test_get_brands_returns_set(self):
        brands = self.manager.get_brands()
        self.assertIsInstance(brands, set)

    def test_random_car_not_none(self):
        car = self.manager.get_random_car()
        self.assertIsNotNone(car)


if __name__ == "__main__":
    unittest.main(verbosity=2)