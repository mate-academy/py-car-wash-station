class Car :
    def __init__(self, comfort_class, clean_mark, brand):
        self.comfort_class = comfort_class
        self.clean_mark = clean_mark
        self.brand = brand


class CarWashStation :
    def __init__(
                self,
                city_distance,
                clean_power,
                average_rating,
                count_of_ratings
                 ):
        self.city_distance = city_distance
        self.clean_power = clean_power
        self.average_rating = average_rating
        self.count_of_ratings = count_of_ratings

    def serve_cars(self, dirty_cars) :
        income = 0
        for car in dirty_cars:
            if car.clean_mark < self.clean_power:
                income += self.calculate_washing_price(car)
                self.wash_single_car(car)
        return income

    def wash_single_car(self, car) :
        if self.clean_power > car.clean_mark:
            car.clean_mark = self.clean_power
        return car.clean_mark

    def calculate_washing_price(self, car) :
        price = (car.comfort_class
            * (self.clean_power - car.clean_mark)
            * self.average_rating / self.city_distance)
        return round(price, 1)

    def rate_service(self, rating) :
        current_total_ratings = self.average_rating * self.count_of_ratings
        updated_total_ratings = current_total_ratings + rating
        self.count_of_ratings += 1
        self.average_rating = (round(updated_total_ratings
                                    / self.count_of_ratings, 1))
        return self.average_rating, self.count_of_ratings
