# CS3 Pair Assessment: Fare System
# Authors:
# Kristelle Rheign M. Betque
# Hermione Yuri G. Deypalubos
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
class Tricycle(Vehicle):
    def __init__(self, plate_number, capacity, barangay):
        super().__init__(plate_number, capacity)
        self.__barangay = barangay
        
    def get_barangay(self):
        return self.__barangay
        
    def set_barangay(self, new_barangay):
        self.__barangay = new_barangay
       
    def compute_fare(self, distance_km):
        if distance_km <= 2 and distance_km > 0:
            return 20.00
        elif distance_km > 2:
            return 20.00 + ((distance_km - 2) *  5)
        else:
            return "distance cannot be less than or equal to 0 km"   
            
    def describe(self):
        return f"Tricycle {self.get_plate_number()} | Barangay: {self.get_barangay()} | Seats: {self.get_capacity()}"
            
           

# ===== Test code (Part 6 only) =====
jeep = Jeepney("NXT 4521", 22, "Cubao - Quiapo")
trike = Tricycle("TRX 108", 3, "San Isidro")
print(jeep.describe())
print(f"Jeepney fare, 3 km: {jeep.compute_fare(3):.2f}")
print(f"Jeepney fare, 10 km: {jeep.compute_fare(10):.2f}")
print(trike.describe())
print(f"Tricycle fare, 2 km: {trike.compute_fare(2):.2f}")
print(f"Tricycle fare, 5 km: {trike.compute_fare(5):.2f}")