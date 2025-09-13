# Superclass
class Vehicle:
    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type

# Subclass
class Automobile(Vehicle):
    def __init__(self, vehicle_type, year, make, model, doors, roof):
        super().__init__(vehicle_type)
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof

# Collect user input
vehicle_type = "car"
year = input("Enter the year of the car: ")
make = input("Enter the make of the car: ")
model = input("Enter the model of the car: ")
doors = input("Enter number of doors (2 or 4): ")
roof = input("Enter type of roof (solid or sun roof): ")

# Create an Automobile object
my_car = Automobile(vehicle_type, year, make, model, doors, roof)

# Display the car information
print("\nHere is the information you entered:")
print(f"  Vehicle type: {my_car.vehicle_type}")
print(f"  Year: {my_car.year}")
print(f"  Make: {my_car.make}")
print(f"  Model: {my_car.model}")
print(f"  Number of doors: {my_car.doors}")
print(f"  Type of roof: {my_car.roof}")
