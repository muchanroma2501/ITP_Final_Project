import math
import random
from models.car import Car
from models.race_car import RaceCar
from models.formula_car import FormulaCar
from data_manager.file_manager import FileManager


class CarIterator:
    """Кастомный итератор для обхода списка машин."""
    def __init__(self, cars: list):
        self._cars = cars
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._cars):
            raise StopIteration
        car = self._cars[self._index]
        self._index += 1
        return car


class RecordManager:

    def __init__(self):
        self._cars: list[Car] = []
        self._file_manager = FileManager()

    # ─── CRUD операции ───────────────────────────────────────

    def add_car(self, car: Car) -> None:
        self._cars.append(car)

    def remove_car(self, car_id: int) -> bool:
        """Удаляет машину из памяти И из CSV файла."""
        before = len(self._cars)
        self._cars = [c for c in self._cars if c.car_id != car_id]
        removed = len(self._cars) < before
        if removed:
            self._file_manager.save_cars(self._cars)  # сразу сохраняем в CSV
        return removed

    def get_car(self, car_id: int) -> Car | None:
        for c in self._cars:
            if c.car_id == car_id:
                return c
        return None

    def all_cars(self) -> list[Car]:
        return list(self._cars)

    # ─── Фильтрация и поиск ──────────────────────────────────

    def get_brands(self) -> set:
        return {c.brand for c in self._cars}

    def cars_by_brand(self, brand: str) -> list[Car]:
        return list(filter(lambda c: c.brand.lower() == brand.lower(), self._cars))

    def cars_sorted_by_speed(self, descending=True) -> list:
        race_cars = [c for c in self._cars if isinstance(c, RaceCar)]
        return sorted(race_cars, key=lambda c: c.top_speed, reverse=descending)

    def cars_above_speed(self, threshold: float) -> list:
        return list(filter(
            lambda c: isinstance(c, RaceCar) and c.top_speed >= threshold,
            self._cars
        ))

    def get_random_car(self) -> Car | None:
        if not self._cars:
            return None
        return random.choice(self._cars)

    # ─── Статистика ──────────────────────────────────────────

    def mileage_summary(self) -> dict:
        mileages = list(map(lambda c: c.mileage, self._cars))
        if not mileages:
            return {}
        return {
            "total": sum(mileages),
            "average": sum(mileages) / len(mileages),
            "max": max(mileages),
            "min": min(mileages),
            "log_total": math.log(sum(mileages) + 1),
        }

    # ─── Итератор ────────────────────────────────────────────

    def iterate_cars(self) -> CarIterator:
        return CarIterator(self._cars)

    # ─── Сохранение и загрузка ───────────────────────────────

    def save(self) -> None:
        self._file_manager.save_cars(self._cars)

    def load(self) -> None:
        raw_cars = self._file_manager.load_cars_raw()
        Car._id_counter = 1
        self._cars = []
        for d in raw_cars:
            car_type = d.get("type", "Car")
            try:
                if car_type == "FormulaCar":
                    car = FormulaCar(
                        d["brand"], d["model"], int(d["year"]),
                        float(d.get("mileage") or 0),
                        float(d.get("top_speed") or 0),
                        int(d.get("engine_cc") or 0),
                        d.get("team", ""),
                        d.get("formula_class", "F1"),
                        float(d.get("downforce_kg") or 0),
                        int(d.get("championships") or 0)
                    )
                elif car_type == "RaceCar":
                    car = RaceCar(
                        d["brand"], d["model"], int(d["year"]),
                        float(d.get("mileage") or 0),
                        float(d.get("top_speed") or 0),
                        int(d.get("engine_cc") or 0),
                        d.get("team", "")
                    )
                else:
                    car = Car(
                        d["brand"], d["model"],
                        int(d["year"]), float(d.get("mileage") or 0)
                    )
                self._cars.append(car)
            except Exception as e:
                print(f"  [WARN] Could not load car {d}: {e}")