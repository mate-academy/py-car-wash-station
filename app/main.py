class Car:
    def __init__(self, comfort_class: int, clean_mark: int, brand: str ) -> None:
        self.comfort_class = comfort_class
        self.clean_mark = clean_mark
        salf.brand = brand

class CarWashStation:
    def __init__(self,
                 distance_from_city: float,
                 clean_power: int,
                 averange_rating: float,
                 count_of_ratings: int)-> None:
        self.distance_from_city_center = distance_from_city_center
        self.clean_power = clean_power
        self.averange_rating = averange_rating
        self.count_of_ratings = count_of_ratings

    def serve_cars(self, list[car]) -> float:
        income = 0.0
        for car in cars:
            if car.clean_mark < self.clean.power:
                income += self.calculate_washing_price(car):
                self.wash_single_car(car)
        return round(income, 1)

     def calculate_washing_price(self, car: Car) -> float: 
         price = (
             car.confort_class
             * (self.clean_power - car.clean_mark)
             * self.averange_rating
             / self.distance_from_city_center  
         )
         return round(price, 1)

    def wash_single_car(self, car: Car) -> None:
        if self.clean_power > car.clean_mark:
            car.clean_mark = self.clean_power
            
    def frate_service(self, rating: int) -> None:
        total_score = self.averange_rating * self.count_of_ratings + rating
        self.count_of_ratings += 1
        self.average_rating = round(total_score / self.count_of_ratings, 1)
