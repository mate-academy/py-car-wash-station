from decimal import Decimal, ROUND_HALF_UP


class Car:
    def __init__(
            self, comfort_class: int, clean_mark: int, brand: str) -> None:
        self.comfort_class = comfort_class
        self.clean_mark = clean_mark
        self.brand = brand


class CarWashStation:
    def __init__(
            self,
            distance_from_city_center: float,
            clean_power: int,
            average_rating: float,
            count_of_ratings: int
    ) -> None:
        self.distance_from_city_center = distance_from_city_center
        self.clean_power = clean_power
        self.average_rating = average_rating
        self.count_of_ratings = count_of_ratings

    def calculate_washing_price(self, car: Car) -> float:
        cleaning_difference = self.clean_power - car.clean_mark

        comfort = Decimal(str(car.comfort_class))
        cleaning = Decimal(str(cleaning_difference))
        rating = Decimal(str(self.average_rating))
        distance = Decimal(str(self.distance_from_city_center))

        price = comfort * cleaning * rating / distance

        rounded_price = price.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)

        return float(rounded_price)

    def wash_single_car(self, car: Car) -> None:
        if car.clean_mark < self.clean_power:
            car.clean_mark = self.clean_power

    def serve_cars(self, cars: list[Car]) -> float:
        total_income = 0

        for car in cars:
            if car.clean_mark < self.clean_power:
                washing_price = self.calculate_washing_price(car)
                total_income += washing_price
                self.wash_single_car(car)

        return round(total_income, 1)

    def rate_service(self, rating: int) -> None:
        total_rating = self.average_rating * self.count_of_ratings

        self.count_of_ratings += 1

        self.average_rating = round(
            (total_rating + rating) / self.count_of_ratings,
            1
        )
