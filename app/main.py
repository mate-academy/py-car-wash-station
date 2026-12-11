
from decimal import Decimal, ROUND_HALF_UP


class Car:
    def __init__(self, comfort_class, clean_mark, brand):
        self.comfort_class = comfort_class
        self.clean_mark = clean_mark
        self.brand = brand


class CarWashStation:
    def __init__(
        self,
        distance_from_city_center,
        clean_power,
        average_rating,
        count_of_ratings
    ):
        self.distance_from_city_center = distance_from_city_center
        self.clean_power = clean_power
        self.average_rating = average_rating
        self.count_of_ratings = count_of_ratings

    def calculate_washing_price(self, car):
        price = (
            car.comfort_class
            * (self.clean_power - car.clean_mark)
            * self.average_rating
            / self.distance_from_city_center
        )

        return float(
            Decimal(str(round(price, 9))).quantize(
                Decimal("0.1"),
                rounding=ROUND_HALF_UP
            )
        )

    def wash_single_car(self, car):
        if self.clean_power > car.clean_mark:
            car.clean_mark = self.clean_power

    def rate_service(self, rate):
        self.average_rating = round(
            (
                self.average_rating * self.count_of_ratings + rate
            ) / (self.count_of_ratings + 1),
            1
        )
        self.count_of_ratings += 1

    def serve_cars(self, cars):
        receipt = 0

        for car in cars:
            if car.clean_mark < self.clean_power:
                receipt += self.calculate_washing_price(car)
                self.wash_single_car(car)

        return round(receipt, 1)
