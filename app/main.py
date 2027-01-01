class Car:
    def __init__(self, comfort_class: int,
                 clean_mark: int, brand: str) -> None:
        self.comfort_class = comfort_class
        self.clean_mark = clean_mark
        self.brand = brand


class CarWashStation:
    def __init__(self, distance_from_city_center: float,
                 clean_power: int, average_rating: float,
                 count_of_ratings: int) -> None:
        self.distance_from_city_center = distance_from_city_center
        self.clean_power = clean_power
        self.average_rating = average_rating
        self.count_of_ratings = count_of_ratings

    def calculate_washing_price(self, car: Car) -> float:
        price_class = car.comfort_class
        difference = self.clean_power - car.clean_mark
        rating_factor = self.average_rating / self.distance_from_city_center
        income = price_class * difference * rating_factor
        return round(income, 1)

    def wash_single_car(self, car: Car) -> bool:
        if car.clean_mark < self.clean_power:
            car.clean_mark = self.clean_power
            return True
        return False

    def rate_service(self, rating: float) -> None:
        old_sum = self.average_rating * self.count_of_ratings
        new_rating = (old_sum + rating) / (self.count_of_ratings + 1)
        self.average_rating = round(new_rating, 1)
        self.count_of_ratings += 1

    def serve_cars(self, cars: list[Car]) -> float:
        total_income = []
        for car in cars:
            income = self.calculate_washing_price(car)
            if self.wash_single_car(car):
                total_income.append(income)
                car.clean_mark = self.clean_power
        return round(sum(total_income), 1)
