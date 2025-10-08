from enums.flight_class import FlightClass

from models.domain import Domain

from optimizer.lahc import LAHC

DOMAIN_SIZE_MAP = {
    'S': 100,
    'M': 1000,
    'L': 10000,
}

if __name__ == "__main__":
    total_flight_options_input = input(f"Enter total amount of flight options or write 'S', 'M' or 'L' to get pre-generated data. Default - 'M': ")
    if not total_flight_options_input:
        total_flight_options_input = 'M'
    
    if total_flight_options_input in ['S', 'M', 'L']:
        total_flight_options = DOMAIN_SIZE_MAP[total_flight_options_input]
        generate_data = False
    else:
        total_flight_options = int(total_flight_options_input)
        generate_data = True

    print("generating instances...")

    domain = Domain(total_flight_options, generate_data)

    print("Available destinations:")

    for i, city in enumerate(domain.cities):
        print(i, city.name.name)

    destination_input = input("Enter destination numbers, where first destination is the starting point (min 2, separated by space). Default - (0 3 10 19): ")
    if not destination_input:
        destination_input = '0 3 10 19'

    destinations = [c for i, c in enumerate(domain.cities) if str(i) in destination_input.split()]

    print("Available flight classes:")

    for i, flight_class in enumerate(FlightClass):
        print(i, flight_class.name)

    flight_class_input = input("Enter desired flight class number. Default - 0: ")
    if not flight_class_input:
        flight_class_input = '0'

    flight_class = next((cl for i, cl in enumerate(FlightClass) if str(i) == flight_class_input), None)

    best_solution, initial_solution = LAHC(domain, destinations, flight_class)

    print("Initial solution:")
    print(initial_solution)
    
    print("Final solution:")
    print(best_solution)

    print(f"Entered destinations: {", ".join(city.name.name for city in destinations)}")
    print(f"Selected flight class: {flight_class.name}\n")

    if generate_data and total_flight_options in DOMAIN_SIZE_MAP.values():
        save_domain = input(f"Press 1 to save current domain data (size = {total_flight_options}): ")

        if save_domain == '1':
            domain.store_to_json()
