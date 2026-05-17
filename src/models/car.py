import re


class Car:
    _id_counter = 1

    def __init__(self, brand, model, year, mileage=0.0):
        self._id = Car._id_counter
        Car._id_counter += 1
        self._brand = self._validate_name(brand, "Brand")
        self._model = self._validate_name(model, "Model")
        self._year = self._validate_year(year)
        self._mileage = self._validate_mileage(mileage)

    @staticmethod
    def _validate_name(value, field):
        if not re.match(r'^[A-Za-z0-9 \-]+$', value):
            raise ValueError(f"{field} must contain only letters, digits, spaces or hyphens.")
        return value.strip()

    @staticmethod
    def _validate_year(year):
        if not (1886 <= int(year) <= 2100):
            raise ValueError("Year must be between 1886 and 2100.")
        return int(year)

    @staticmethod
    def _validate_mileage(mileage):
        if float(mileage) < 0:
            raise ValueError("Mileage cannot be negative.")
        return float(mileage)

    @property
    def car_id(self):
        return self._id

    @property
    def brand(self):
        return self._brand

    @property
    def model(self):
        return self._model

    @property
    def year(self):
        return self._year

    @property
    def mileage(self):
        return self._mileage

    @mileage.setter
    def mileage(self, value):
        self._mileage = self._validate_mileage(value)

    def to_dict(self):
        return {
            "id": self._id,
            "type": self.__class__.__name__,
            "brand": self._brand,
            "model": self._model,
            "year": self._year,
            "mileage": self._mileage,
        }

    def display_info(self):
        return (f"[#{self._id}] {self._brand} {self._model} "
                f"({self._year}) | Mileage: {self._mileage:,.1f} km")

    def __repr__(self):
        return f"Car(id={self._id}, brand={self._brand!r}, model={self._model!r}, year={self._year})"