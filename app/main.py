class Car:
    def __init__(
        self,
        brand: str,
        comfort_level: int,
        clean_mark: int,
    ) -> None:
        self.brand = brand
        self.comfort_level = comfort_level
        self.clean_mark = clean_mark


class CarWashStation:
    def __init__(
        self,
        rating: float,
        distance: int,
        clean_power: int,
    ) -> None:
        self.rating = rating
        self.distance = distance
        self.clean_power = clean_power

    def count_price(self, car: Car) -> float:
        price = (
            car.comfort_level
            * (self.clean_power - car.clean_mark)
            * self.rating
            / self.distance
        )
        return round(price, 1)

    def serve_cars(self, cars: list) -> float:
        total = 0
        for car in cars:
            total += self.count_price(car)
            car.clean_mark = self.clean_power
        return round(total, 1)
