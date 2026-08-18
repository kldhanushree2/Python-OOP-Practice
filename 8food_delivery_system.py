'''Food Delivery System — Four Pillars
Concept: Encapsulation, Abstraction, Inheritance and Polymorphism
Build a small food-delivery system containing User, Restaurant, Food, Order and Payment.
Requirements:
• User information must be encapsulated.
• Payment must use an abstraction.
• Support multiple payment types.
• Create different user types such as Customer and DeliveryPartner.
• An Order must contain food items and calculate its total.
• Payment must be processed polymorphically.
Suggested flow: Customer ® Order ® Calculate Total ® Payment'''

from abc import ABC, abstractmethod

class User:
    def __init__(self, name, phone):
        self.__name = name
        self.__phone = phone

    def get_name(self):
        return self.__name

    def get_phone(self):
        return self.__phone

class Customer(User):
    def place_order(self, order):
        print(self.get_name(), "placed an order")

class DeliveryPartner(User):
    def deliver_order(self, order):
        print(self.get_name(), "is delivering the order")

class Food:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Restaurant:
    def __init__(self, name):
        self.name = name
        self.foods = []

    def add_food(self, food):
        self.foods.append(food)

class Order:
    def __init__(self, customer, restaurant):
        self.customer = customer
        self.restaurant = restaurant
        self.food_items = []

    def add_food(self, food):
        self.food_items.append(food)

    def calculate_total(self):
        total = 0

        for food in self.food_items:
            total += food.price

        return total

    def display_order(self):
        print("Customer:", self.customer.get_name())
        print("Restaurant:", self.restaurant.name)

        print("Food Items:")
        for food in self.food_items:
            print(food.name, "-", food.price)

        print("Total:", self.calculate_total())

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

class CardPayment(Payment):

    def pay(self, amount):
        print("Paid", amount, "using Card")

class UPIPayment(Payment):

    def pay(self, amount):
        print("Paid", amount, "using UPI")

class CashPayment(Payment):

    def pay(self, amount):
        print("Paid", amount, "using Cash")

customer = Customer("Dhanu", "9876543210")
delivery = DeliveryPartner("Daru", "9876501234")
restaurant = Restaurant("ABC Restaurant")

pizza = Food("Pizza", 250)
burger = Food("Burger", 150)
juice = Food("Juice", 80)

restaurant.add_food(pizza)
restaurant.add_food(burger)
restaurant.add_food(juice)

order = Order(customer, restaurant)

order.add_food(pizza)
order.add_food(burger)
order.add_food(juice)

order.display_order()

print()

customer.place_order(order)
delivery.deliver_order(order)
payment = UPIPayment()
total = order.calculate_total()
payment.pay(total)