class Car:
    # write your code here
    def __init__(self, comfort: int, clean: int, brand: str) -> None:
        self.comfort_class = comfort
        self.clean_mark = clean
        self.brand = brand


class CarWashStation:
    # write your code here
    def __init__(self, distance: float, power: int, 
                 rating: float, count: int) -> None:
        self.distance_from_city_center = distance
        self.clean_power = power
        self.average_rating = rating
        self.count_of_ratings = count

    def calculate_washing_price(self, car: Car) -> float:
        return round(car.comfort_class * (self.clean_power - car.clean_mark) * self.average_rating
                     / self.distance_from_city_center, 1)

    def serve_cars(self, cars: Car) -> float:
        income=0
        for car in cars: 
            if self.clean_power > car.clean_mark: 
                income += self.calculate_washing_price(car) 
                car.clean_mark= self.clean_power
        return income
        
    def rate_service( self, rating: float) -> None:
        self.average_rating = round((self.average_rating * self.count_of_ratings + rating)
                                    / (self.count_of_ratings + 1)) 
        self.count_of_ratings += 1

    def wash_single_car(self, car: Car) -> None:
        if self.clean_power > car.clean_mark:
            car.clean_mark = self.clean_power
