FARE_RATE = 14

name = input("Enter passenger name: ").strip()
if name == "":
    print("Error: Passenger name cannot be empty.")
    name = input("Please re-enter passenger name: ").strip()

distance_input = input("Enter distance (km): ").strip()
valid_distance = False
try:
    distance = float(distance_input)
    if distance > 0:
        valid_distance = True
except ValueError:
    valid_distance = False

if not valid_distance:
    print("Error: Distance must be a number greater than 0.")
    distance_input = input("Please re-enter distance (km): ").strip()
    try:
        distance = float(distance_input)
        if distance > 0:
            valid_distance = True
    except ValueError:
        valid_distance = False

passengers_input = input("Enter number of passengers: ").strip()
valid_passengers = False
if passengers_input.isdigit() and int(passengers_input) > 0:
    passengers = int(passengers_input)
    valid_passengers = True
else:
    print("Error: Number of passengers must be a positive whole number.")
    passengers_input = input("Please re-enter number of passengers: ").strip()
    if passengers_input.isdigit() and int(passengers_input) > 0:
        passengers = int(passengers_input)
        valid_passengers = True

if name != "" and valid_distance and valid_passengers:
    total_fare = distance * FARE_RATE * passengers
    print("\nPassenger:", name)
    print("Total Fare: PHP", round(total_fare, 2))
else:
    print("\nUnable to calculate fare due to invalid input.")
