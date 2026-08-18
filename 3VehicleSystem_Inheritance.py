'''Vehicle System — Inheritance
Concept: Inheritance
Create a parent class Vehicle and child classes Car, Bike and Truck.
Vehicle should contain common properties such as brand, speed and fuel.
Each child class must have at least one unique property:
• Car — numberOfDoors
• Bike — hasGear
• Truck — loadCapacity
Create objects of all three classes and display their information.'''
class Vehicle:
    def __init__(self,brand,speed,fuel):
        self.brand=brand
        self.speed=speed 
        self.fuel=fuel
    def display(self):
        print("brand:",self.brand)
        print("speed:",self.speed)
        print("brand:",self.fuel)
    
class Car(Vehicle):
    def __init__(self,brand,speed,fuel,noofdoor):
        super().__init__(brand,speed,fuel)
        self.noofdoors=noofdoor
    def display(self):
        super().display()
        print("no of doors:",self.noofdoors)

class Bike(Vehicle):
     def __init__(self,brand,speed,fuel,hasgear):
        super().__init__(brand,speed,fuel)
        self.hasgear=hasgear
     def display(self):
        super().display()
        print("has gear:",self.hasgear)
    
class Truck(Vehicle):
    def __init__(self,brand,speed,fuel,loadcap):
        super().__init__(brand,speed,fuel)
        self.loadcap=loadcap
    def display(self):
        super().display()
        print("load capacity:",self.loadcap)
        
        
def main():
    c = Car("Toyota", 180, "Petrol", 4)
    b = Bike("Yamaha", 120, "Petrol", True)
    t = Truck("Volvo", 100, "Diesel", 20)
    c.display()
    b.display()
    t.display()
if __name__=="__main__":
    main()