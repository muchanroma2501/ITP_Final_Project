import re
import sys
from models.race_car import RaceCar
from models.formula_car import FormulaCar
from models.car import Car
from data_manager.record_manager import RecordManager


def get_int(prompt: str, min_val=None, max_val=None) -> int:
    while True:
        try:
            val = int(input(prompt).strip())
            if min_val is not None and val < min_val:
                print(f"  Must be ≥ {min_val}.")
                continue
            if max_val is not None and val > max_val:
                print(f"  Must be ≤ {max_val}.")
                continue
            return val
        except ValueError:
            print("  Please enter a valid integer.")


def get_float(prompt: str, min_val=0.0) -> float:
    while True:
        try:
            val = float(input(prompt).strip())
            if val < min_val:
                print(f"  Must be ≥ {min_val}.")
                continue
            return val
        except ValueError:
            print("  Please enter a valid number.")


def get_str(prompt: str, pattern: str = r'.+') -> str:
    while True:
        val = input(prompt).strip()
        if re.match(pattern, val):
            return val
        print("  Invalid input. Try again.")


class Menu:

    def __init__(self, manager: RecordManager):
        self._manager = manager

    def run(self):
        print("\n" + "═" * 55)
        print("  🏎  RACE CARS MANAGEMENT SYSTEM  🏁")
        print("═" * 55)
        self._manager.load()
        print("  Data loaded from disk.\n")

        while True:
            self._print_main_menu()
            choice = input("  Your choice: ").strip()

            if choice == "1":
                self._menu_add_car()
            elif choice == "2":
                self._menu_list_cars()
            elif choice == "3":
                self._menu_delete_car()
            elif choice == "4":
                self._menu_search()
            elif choice == "5":
                self._menu_statistics()
            elif choice == "6":
                self._manager.save()
                print("\n  ✅  Data saved. Goodbye!\n")
                sys.exit(0)
            else:
                print("  ⚠  Unknown option. Try again.")

    def _print_main_menu(self):
        print("\n" + "─" * 45)
        print("  [1] Add Car")
        print("  [2] List All Cars")
        print("  [3] Delete Car")
        print("  [4] Search / Filter Cars")
        print("  [5] Statistics")
        print("  [6] Save & Exit")
        print("─" * 45)

    def _menu_add_car(self):
        print("\n  Car type: [1] Basic Car  [2] Race Car  [3] Formula Car")
        t = input("  Choice: ").strip()
        try:
            brand   = get_str("  Brand: ", r'^[A-Za-z0-9 \-]+$')
            model   = get_str("  Model: ", r'^[A-Za-z0-9 \-]+$')
            year    = get_int("  Year: ", 1886, 2100)
            mileage = get_float("  Mileage (km): ")

            if t == "1":
                car = Car(brand, model, year, mileage)

            elif t == "2":
                speed  = get_float("  Top Speed (km/h): ")
                engine = get_int("  Engine (cc): ", 0)
                team   = get_str("  Team: ")
                car = RaceCar(brand, model, year, mileage, speed, engine, team)

            elif t == "3":
                speed     = get_float("  Top Speed (km/h): ")
                engine    = get_int("  Engine (cc): ", 0)
                team      = get_str("  Team: ")
                print(f"  Formula classes: {FormulaCar.FORMULA_CLASSES}")
                fclass    = get_str("  Class: ")
                downforce = get_float("  Downforce (kg): ")
                champs    = get_int("  Championships: ", 0)
                car = FormulaCar(brand, model, year, mileage, speed,
                                 engine, team, fclass, downforce, champs)
            else:
                print("  Invalid type.")
                return

            self._manager.add_car(car)
            self._manager.save()  # сразу сохраняем в CSV
            print(f"\n  ✅  Added: {car.display_info()}")

        except ValueError as e:
            print(f"  ❌  Error: {e}")

    def _menu_list_cars(self):
        cars = self._manager.all_cars()
        if not cars:
            print("  No cars registered.")
            return
        print(f"\n  {'─' * 50}")
        for car in self._manager.iterate_cars():
            print(f"  {car.display_info()}")
        print(f"  {'─' * 50}")
        print(f"  Total: {len(cars)} car(s).")

    def _menu_delete_car(self):
        cars = self._manager.all_cars()
        if not cars:
            print("  No cars registered.")
            return

        # Показываем список перед удалением
        print(f"\n  {'─' * 50}")
        for car in cars:
            print(f"  {car.display_info()}")
        print(f"  {'─' * 50}")

        car_id = get_int("  Enter Car ID to delete: ", 1)
        car = self._manager.get_car(car_id)

        if not car:
            print(f"  ❌  Car with ID #{car_id} not found.")
            return

        # Подтверждение удаления
        print(f"\n  ⚠  You are about to delete: {car.display_info()}")
        confirm = input("  Are you sure? (yes/no): ").strip().lower()

        if confirm == "yes":
            self._manager.remove_car(car_id)
            print(f"  ✅  Car #{car_id} deleted successfully.")
        else:
            print("  Deletion cancelled.")

    def _menu_search(self):
        print("  [1] By brand  [2] Cars above speed  [3] Random car")
        ch = input("  Choice: ").strip()

        if ch == "1":
            brand = get_str("  Brand name: ")
            cars = self._manager.cars_by_brand(brand)
            if not cars:
                print("  None found.")
            else:
                for c in cars:
                    print(f"  {c.display_info()}")

        elif ch == "2":
            threshold = get_float("  Min speed (km/h): ")
            cars = self._manager.cars_above_speed(threshold)
            print(f"  Found {len(cars)} car(s) above {threshold} km/h.")
            for c in cars:
                print(f"  {c.display_info()}")

        elif ch == "3":
            car = self._manager.get_random_car()
            print(f"  🎲 Random: {car.display_info() if car else 'No cars.'}")

    def _menu_statistics(self):
        summary = self._manager.mileage_summary()
        if not summary:
            print("  No data.")
            return

        print(f"\n  ── Mileage Statistics ──")
        print(f"  Total mileage : {summary['total']:,.1f} km")
        print(f"  Average       : {summary['average']:,.1f} km")
        print(f"  Max           : {summary['max']:,.1f} km")
        print(f"  Min           : {summary['min']:,.1f} km")

        print(f"\n  ── Top Cars by Speed ──")
        top = self._manager.cars_sorted_by_speed()[:5]
        if not top:
            print("  No race cars to rank.")
        else:
            for i, c in enumerate(top, 1):
                print(f"  {i}. {c.brand} {c.model} — {c.top_speed} km/h")

        brands = self._manager.get_brands()
        print(f"\n  Unique brands : {', '.join(sorted(brands))}")