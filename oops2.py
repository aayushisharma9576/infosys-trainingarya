#create a car class with properties-- model,fuel,type and price.and also add two methods ;one to display the car's details and other to calculate the price after applying a discount
class Car:
    def __init__(self, model, fuel, brand, price):
        self.model = model
        self.fuel = fuel
        self.brand  = brand
        self.price = price
    def display_details(self):
        print("Model:", self.model)
        print("Fuel:", self.fuel)
        print("Brand:", self.brand)
        print("Price:", self.price)
     
     #method to calculate the price after applying a discount
    def calculate_discouunt(self, discount):
        final_price = self.price - (self.price * discount / 100)
        print("Price after discount:", final_price)
     
     
     #creating an object of the car class
car1 = Car("Model X", "Electric", "Tesla", 80000)
car1.display_details()
car1.calculate_discouunt(10)  #applying a discount of 10%      