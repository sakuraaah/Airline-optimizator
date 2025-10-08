from enums.flight_class import FlightClass

from models.domain import Domain

from optimizer.lahc import LAHC

if __name__ == "__main__":
    print("generating instances...")

    domain = Domain()

    print("Available destinations:")

    for i, city in enumerate(domain.cities):
        print(i, city.name.name)

    destination_input = input("Enter destination numbers, where first destination is the starting point (min 2, separated by space): ")
    destinations = [c for i, c in enumerate(domain.cities) if str(i) in destination_input.split()]

    print("Available flight classes:")

    for i, flight_class in enumerate(FlightClass):
        print(i, flight_class.name)

    flight_class_input = input("Enter desired flight class number: ")
    flight_class = next((cl for i, cl in enumerate(FlightClass) if str(i) == flight_class_input), None)

    best_solution, initial_solution = LAHC(domain, destinations, flight_class)

    print("Initial solution:")
    print(initial_solution)
    
    print("Final solution:")
    print(best_solution)
