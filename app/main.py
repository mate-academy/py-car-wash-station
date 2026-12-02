from typing import List


class Car:
    def __init__(self, comfort_class: int, clean_mark: int,
                 brand: str) -> None:
        self.comfort_class = comfort_class
        self.clean_mark = clean_mark
        self.brand = brand


class CarWashStation:
    def __init__(self, distance_from_city_center: float, clean_power: int,
                 average_rating: float, count_of_ratings: int) -> None:
        self.distance_from_city_center = distance_from_city_center
        self.clean_power = clean_power
        self.average_rating = average_rating
        self.count_of_ratings = count_of_ratings

    def serve_cars(self, cars: List[Car]) -> float:
        income = 0
        for car in cars:
            if car.clean_mark < self.clean_power:
                income += ((self.clean_power - car.clean_mark)
                           * car.comfort_class * self.average_rating
                           / self.distance_from_city_center)
                self.wash_single_car(car)
        return round(income, 1)

    def calculate_washing_price(self, car: Car) -> float:
        if car.clean_mark < self.clean_power:
            return round((self.clean_power - car.clean_mark)
                         * car.comfort_class * self.average_rating / 5
                         / self.distance_from_city_center, 1)

    def wash_single_car(self, car: Car) -> int:
        if car.clean_mark < self.clean_power:
            car.clean_mark = self.clean_power
        return car.clean_mark

    def rate_service(self, mark: int) -> float:
        self.average_rating = round((mark + self.average_rating
                                     * self.count_of_ratings)
                                    / (self.count_of_ratings + 1), 1)
        self.count_of_ratings += 1

        return self.average_rating
