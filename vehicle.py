from abc import ABC, abstractmethod


class Vehicle(ABC):

    def __init__(self, vehicle_number, brand, rental_price):
        if not vehicle_number.strip():
            raise ValueError("Vehicle number cannot be empty.")
        if not brand.strip():
            raise ValueError("Brand cannot be empty.")
        if rental_price <= 0:
            raise ValueError("Rental price must be greater than zero.")

        self._vehicle_number = vehicle_number
        self._brand = brand
        self._rental_price = rental_price

    @property
    def vehicle_number(self):
        return self._vehicle_number

    @property
    def brand(self):
        return self._brand

    @property
    def rental_price(self):
        return self._rental_price

    @property
    @abstractmethod
    def vehicle_type(self):
        pass

    @abstractmethod
    def calculate_rental(self, days):
        pass

    @abstractmethod
    def specific_details(self):
        pass

    def _calculate_discounted_amount(self, days):
        self._validate_rental_days(days)
        total = self.rental_price * days
        discount_rate = self._get_discount_rate(days)
        return round(total * (1 - discount_rate), 2)

    @staticmethod
    def _validate_rental_days(days):
        if days <= 0:
            raise ValueError("Rental days must be greater than zero.")

    @staticmethod
    def _get_discount_rate(days):
        if 4 <= days <= 7:
            return 0.10
        if days >= 8:
            return 0.15
        return 0.0

    def display_details(self):
        return (
            f"Vehicle Type: {self.vehicle_type}\n"
            f"Vehicle Number: {self.vehicle_number}\n"
            f"Brand: {self.brand}\n"
            f"Daily Rental Price: Rs. {self.rental_price:.2f}\n"
            f"{self.specific_details()}"
        )


class Car(Vehicle):

    def __init__(self, vehicle_number, brand, rental_price, seats):
        super().__init__(vehicle_number, brand, rental_price)
        if seats <= 0:
            raise ValueError("Number of seats must be greater than zero.")
        self._seats = seats

    @property
    def vehicle_type(self):
        return "Car"

    @property
    def seats(self):
        return self._seats

    def calculate_rental(self, days):
        return self._calculate_discounted_amount(days)

    def specific_details(self):
        return f"Number of Seats: {self.seats}"


class Bike(Vehicle):

    def __init__(self, vehicle_number, brand, rental_price, engine_capacity):
        super().__init__(vehicle_number, brand, rental_price)
        if engine_capacity <= 0:
            raise ValueError("Engine capacity must be greater than zero.")
        self._engine_capacity = engine_capacity

    @property
    def vehicle_type(self):
        return "Bike"

    @property
    def engine_capacity(self):
        return self._engine_capacity

    def calculate_rental(self, days):
        return self._calculate_discounted_amount(days)

    def specific_details(self):
        return f"Engine Capacity: {self.engine_capacity} cc"
