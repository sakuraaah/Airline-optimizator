from enums.flight_class import FlightClass

from models.domain import Domain

if __name__ == "__main__":
    print("generating instances...")

    domain = Domain()

    print("Available destinations:")

    for i, city in enumerate(domain.cities):
        print(i, city.name.name)

    destination_input = input("Enter destination numbers (separated by space): ")
    destinations = [c for i, c in enumerate(domain.cities) if i in destination_input.split()]

    print("Available flight classes:")

    for i, flight_class in enumerate(FlightClass):
        print(i, flight_class.name)

    flight_class_input = input("Enter desired flight class number: ")
    flight_class = next((cl for i, cl in enumerate(FlightClass) if i == flight_class_input), None)
