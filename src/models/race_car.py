from .car import Car


class RaceCar(Car):

    def __init__(self, brand, model, year,
                 mileage=0.0, top_speed=0.0,
                 engine_cc=0, team="Independent"):
        super().__init__(brand, model, year, mileage)
        self._top_speed = float(top_speed)
        self._engine_cc = int(engine_cc)
        self._team = team
        self._records = []

    @property
    def top_speed(self):
        return self._top_speed

    @top_speed.setter
    def top_speed(self, value):
        if value < 0:
            raise ValueError("Speed cannot be negative.")
        self._top_speed = float(value)

    @property
    def engine_cc(self):
        return self._engine_cc

    @property
    def team(self):
        return self._team

    @property
    def records(self):
        return list(self._records)

    def add_record(self, year, event, speed, position=1):
        record = {
            "year": int(year),
            "event": event,
            "speed_kmh": float(speed),
            "position": int(position),
        }
        self._records.append(record)
        if float(speed) > self._top_speed:
            self._top_speed = float(speed)

    def display_info(self):
        base = super().display_info()
        return (f"{base} | Team: {self._team} "
                f"| Top Speed: {self._top_speed} km/h "
                f"| Engine: {self._engine_cc} cc")

    def to_dict(self):
        d = super().to_dict()
        d.update({
            "top_speed": self._top_speed,
            "engine_cc": self._engine_cc,
            "team": self._team,
        })
        return d

    def __repr__(self):
        return (f"RaceCar(id={self.car_id}, brand={self.brand!r}, "
                f"model={self.model!r}, top_speed={self._top_speed})")