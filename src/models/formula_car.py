from .race_car import RaceCar


class FormulaCar(RaceCar):

    FORMULA_CLASSES = {"F1", "F2", "F3", "FE", "IndyCar", "NASCAR"}

    def __init__(self, brand, model, year,
                 mileage=0.0, top_speed=0.0,
                 engine_cc=0, team="Independent",
                 formula_class="F1", downforce_kg=0.0,
                 championships=0):
        super().__init__(brand, model, year, mileage, top_speed, engine_cc, team)
        if formula_class not in self.FORMULA_CLASSES:
            raise ValueError(f"formula_class must be one of {self.FORMULA_CLASSES}")
        self._formula_class = formula_class
        self._downforce_kg = float(downforce_kg)
        self._championships = int(championships)

    @property
    def formula_class(self):
        return self._formula_class

    @property
    def downforce_kg(self):
        return self._downforce_kg

    @property
    def championships(self):
        return self._championships

    @championships.setter
    def championships(self, value):
        if value < 0:
            raise ValueError("Championships cannot be negative.")
        self._championships = int(value)

    def display_info(self):
        base = super().display_info()
        return (f"{base} | Class: {self._formula_class} "
                f"| Downforce: {self._downforce_kg} kg "
                f"| Championships: {self._championships}")

    def to_dict(self):
        d = super().to_dict()
        d.update({
            "formula_class": self._formula_class,
            "downforce_kg": self._downforce_kg,
            "championships": self._championships,
        })
        return d

    def __repr__(self):
        return (f"FormulaCar(id={self.car_id}, brand={self.brand!r}, "
                f"class={self._formula_class!r})")