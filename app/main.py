class Car:
    def __init__(self, comfort_class: int,
                 clean_mark: int, brand: str, **kwargs) -> None:
        """

        :param comfort_class:  comfort class of a car, from 1 to 7
        :param clean_mark: car cleanness mark,
         from very dirty - 1 to absolutely clean - 10
        :param brand: brand of the car
        """

        if len(kwargs) >= 3:
            self.comfort_class = kwargs["comfort_class"]
            self.clean_mark = kwargs["clean_mark"]
            self.brand = kwargs["brand"]
        else:
            self.comfort_class = comfort_class
            self.clean_mark = clean_mark
            self.brand = brand


class CarWashStation:
    def __init__(self, distance_from_city_center: float, clean_power: int,
                 average_rating: float, count_of_ratings: int) -> None:
        """

        :param distance_from_city_center: how far station from the city center,
         from 1.0 to 10.0
        :param clean_power: clean_mark to which this car wash station washes
        (yes, not all stations can clean your car completely)
        :param average_rating: average rating of the station, from 1.0 to 5.0,
         rounded to 1 decimal
        :param count_of_ratings: number of people who rated
        """
        self.distance_from_city_center = distance_from_city_center
        self.clean_power = clean_power
        self.average_rating = average_rating
        self.count_of_ratings = count_of_ratings

        self.rate_list = []

    def serve_cars(self, cars: list) -> float:
        """
        method, that takes a list of Car's,
        washes only cars with clean_mark < clean_power of wash station

        :return: income of CarWashStation for serving this list of Car's,
         rounded to 1 decimal
        """
        income = 0

        for car in cars:
            if car.clean_mark < self.clean_power:
                income += self.calculate_washing_price(car)
                self.wash_single_car(car)

        return round(income, 1)

    def calculate_washing_price(self, car: Car) -> float:
        """
        method, that calculates cost for a single car wash,
        cost is calculated as: car's comfort class * difference
        between wash station's clean power and car's clean mark
        * car wash station rating / car wash station distance
        to the center of the city
        :return: number rounded to 1 decimal
        """
        washing_price = round(
            car.comfort_class
            * (self.clean_power - car.clean_mark)
            * self.average_rating
            / self.distance_from_city_center,
            1
        )

        return washing_price

    def wash_single_car(self, car: Car) -> None:
        """
        method, that washes a single car,
        so it should have clean_mark equals wash station's clean_power,
        if wash_station.clean_power is greater than car.clean_mark
        :param car: car to wash
        :return:
        """
        if car.clean_mark < self.clean_power:
            car.clean_mark = self.clean_power

    def rate_service(self, rate: float) -> None:
        """
        method that adds a single rate to the wash station,
        and based on this single rate average_rating
        and count_of_ratings should be changed
        :return: nothing
        """
        self.rate_list.append(rate)

        self.average_rating = (
            round((self.average_rating * self.count_of_ratings + rate)
                  / (self.count_of_ratings + 1), 1))
        self.count_of_ratings += 1
