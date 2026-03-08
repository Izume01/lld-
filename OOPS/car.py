# this is abstraction car class lld 

from abc import ABC,abstractmethod

class Car(ABC):
    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def shift_gear(self, gear):
        pass

    @abstractmethod
    def accelerate(self):
        pass

    @abstractmethod
    def brake(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass
        
class SportsCar(Car):
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model
        self.engine_on = False
        self.speed = 0
        self.gear = 0
        
    def start_engine(self):
        self.engine_on = True
        print(f"{self.brand} {self.model} engine started")

    def shift_gear(self, gear):
        if self.engine_on:
            self.gear = gear
            print(f"{self.brand} {self.model} shifted to gear {gear}")
        else:
            print("Start the engine first")
            
    def accelerate(self):
        if self.engine_on:
            self.speed += 10
            print(f"{self.brand} {self.model} accelerated to {self.speed} km/h")
        else:
            print("Start the engine first")
            
    def brake(self):
        if self.engine_on and self.speed > 0:
            self.speed -= 10
            print(f"{self.brand} {self.model} slowed down to {self.speed} km/h")
        else:
            print("Start the engine first or the car is already stopped")
            
    def stop_engine(self):
        if self.engine_on:
            self.engine_on = False
            self.speed = 0
            self.gear = 0
            print(f"{self.brand} {self.model} engine stopped")
        else:
            print("Engine is already off")
            
car = SportsCar("Ferrari", "488 GTB")
car.start_engine()
car.shift_gear(1)
car.accelerate()
car.shift_gear(2)
car.accelerate()
car.brake()
car.stop_engine()