# CS3 Pair Assessment: Fare System
# Authors:
# Kristelle Rheign M. Betque
# Section: 9-Lithium

from abc import ABC, abstractmethod

class Vehicle(ABC):
    """Abstract base class for every public vehicle."""
    
    def __init__(self, plate_number, capacity):
        self.__plate_number = plate_number
        self.__capacity = capacity

    def get_plate_number(self):
        return self.__plate_number

    def set_plate_number(self, plate_number):
        self.__plate_number = plate_number

    def get_capacity(self):
        return self.__capacity
        
    def set_capacity(self, new_capacity):
        if new_capacity > 0 and new_capacity == round(new_capacity):
            self.__capacity = new_capacity
        else:
            print("Invalid capacity")

    @abstractmethod
    def compute_fare(self, distance_km):
        pass

    @abstractmethod
    def describe(self):
        pass

# ===== Jeepney class (Developer A) =====
class Jeepney(Vehicle):
    def __init__(self, plate_number, capacity, route):
        super().__init__(plate_number, capacity)
        self.__route = route

    def get_route(self):
        return self.__route

    def set_route(self, route):
        self.__route = route

    def compute_fare(self, distance_km):
        if distance_km <= 4:
            return 13.00
        return round(13.00 + ((distance_km - 4) * 1.80), 2)

    def describe(self):
        return f"Jeepney {self.get_plate_number()} | Route: {self.__route} | Seats: {self.get_capacity()}"
# ==== Tricycle class (Developer B) =====

# ===== Test code (Part 6 only) =====