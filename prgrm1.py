class Vehicle:
    def display_info(self):
        print("This is a Vehicle");
class Car(Vehicle):
    def display_info(self):
        print("This is a Car");
class Bike(Vehicle):
    def display_info(self):
        print("This is a Bike");
V=Vehicle();
C=Car();
B=Bike();
V.display_info();
C.display_info();
B.display_info();


