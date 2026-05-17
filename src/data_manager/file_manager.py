import csv
import os
from datetime import datetime


def log_action(func):
    """Декоратор: логирует каждую операцию с файлом."""
    def wrapper(*args, **kwargs):
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"  [LOG {ts}] Calling {func.__name__}()")
        result = func(*args, **kwargs)
        print(f"  [LOG {ts}] {func.__name__}() completed.")
        return result
    return wrapper


class FileManager:

    # Папка records/ в корне проекта
    BASE_DIR = os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
        "records"
    )
    CARS_CSV = os.path.join(BASE_DIR, "cars.csv")

    FIELDNAMES = [
        "id", "type", "brand", "model", "year", "mileage",
        "top_speed", "engine_cc", "team",
        "formula_class", "downforce_kg", "championships"
    ]

    def __init__(self):
        os.makedirs(self.BASE_DIR, exist_ok=True)

    @log_action
    def save_cars(self, cars: list) -> None:
        """Сохраняет все машины в cars.csv."""
        with open(self.CARS_CSV, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=self.FIELDNAMES)
            writer.writeheader()
            for car in cars:
                d = car.to_dict()
                # Заполняем пустые поля пустой строкой
                row = {field: d.get(field, "") for field in self.FIELDNAMES}
                writer.writerow(row)
        print(f"  Saved {len(cars)} cars → {self.CARS_CSV}")

    @log_action
    def load_cars_raw(self) -> list[dict]:
        """Загружает сырые данные из cars.csv."""
        if not os.path.exists(self.CARS_CSV):
            return []
        with open(self.CARS_CSV, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            return list(reader)

    def delete_car_by_id(self, car_id: int, cars: list) -> bool:
        """Удаляет машину с нужным id из CSV и возвращает True если удалена."""
        before = len(cars)
        updated = [c for c in cars if c.car_id != car_id]
        if len(updated) == before:
            return False  # машина не найдена
        self.save_cars(updated)
        return True