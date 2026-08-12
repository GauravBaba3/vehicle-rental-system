
import unittest

from vehicle import Bike, Car


class TestVehicleRentalSystem(unittest.TestCase):
    def setUp(self):
        self.car = Car("KA-01-AB-1234", "Toyota", 2500, 5)
        self.bike = Bike("KA-01-CD-5678", "Honda", 800, 160)

    def test_car_creation(self):
        self.assertEqual(self.car.vehicle_number, "KA-01-AB-1234")
        self.assertEqual(self.car.brand, "Toyota")
        self.assertEqual(self.car.seats, 5)
        self.assertEqual(self.car.vehicle_type, "Car")

    def test_bike_creation(self):
        self.assertEqual(self.bike.vehicle_number, "KA-01-CD-5678")
        self.assertEqual(self.bike.brand, "Honda")
        self.assertEqual(self.bike.engine_capacity, 160)
        self.assertEqual(self.bike.vehicle_type, "Bike")

    def test_rental_for_one_to_three_days(self):
        self.assertEqual(self.car.calculate_rental(2), 5000)
        self.assertEqual(self.bike.calculate_rental(3), 2400)

    def test_rental_for_four_to_seven_days(self):
        self.assertEqual(self.car.calculate_rental(4), 9000)
        self.assertEqual(self.bike.calculate_rental(7), 5040)

    def test_rental_for_eight_or_more_days(self):
        self.assertEqual(self.car.calculate_rental(10), 21250)
        self.assertEqual(self.bike.calculate_rental(8), 5440)

    def test_invalid_rental_days(self):
        with self.assertRaises(ValueError):
            self.car.calculate_rental(0)
        with self.assertRaises(ValueError):
            self.bike.calculate_rental(-1)

    def test_basic_validation(self):
        with self.assertRaises(ValueError):
            Car("", "Toyota", 2500, 5)
        with self.assertRaises(ValueError):
            Bike("KA-01-XY-0001", "", 800, 160)
        with self.assertRaises(ValueError):
            Car("KA-01-XY-0001", "Toyota", 0, 5)
        with self.assertRaises(ValueError):
            Car("KA-01-XY-0001", "Toyota", 2500, 0)
        with self.assertRaises(ValueError):
            Bike("KA-01-XY-0001", "Honda", 800, 0)


if __name__ == "__main__":
    unittest.main()
