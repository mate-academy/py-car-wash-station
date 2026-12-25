class Car:
    def __init__(self, comfort_class: int,
                 clean_mark: int, brand: str) -> None:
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

    def serve_cars(self, cars: list[Car]) -> float:
        income = 0
        for car in cars:
            if self.clean_power > car.clean_mark:
                income_prediction = self.calculate_washing_price(car)
                self.wash_single_car(car)
                income += income_prediction
        return round(income, 1)

    def calculate_washing_price(self, car: Car) -> float:
        cleaning_value = self.clean_power - car.clean_mark
        niceness_value = self.average_rating / self.distance_from_city_center
        washing_price = car.comfort_class * cleaning_value * niceness_value
        return round(washing_price, 1)

    def wash_single_car(self, car: Car) -> None:
        if self.clean_power > car.clean_mark:
            car.clean_mark = self.clean_power

    def rate_service(self, rating: float) -> None:
        new_count = self.count_of_ratings + 1
        rating_sum = (self.average_rating * self.count_of_ratings) + rating
        self.average_rating = round(rating_sum / new_count, 1)
        self.count_of_ratings = new_count
